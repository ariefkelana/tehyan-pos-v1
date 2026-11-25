'use strict';

const express = require('express');
const { body, validationResult } = require('express-validator');
const { requireAuth, requireAdmin } = require('../middleware/auth');
const admin = require('../lib/firebase');
const { recordAuditLog } = require('../utils/auditLog');

const router = express.Router();

const handleValidation = (req, res) => {
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    res.status(422).json({ success: false, errors: errors.array() });
    return true;
  }
  return false;
};

// GET /api/users
router.get('/', requireAuth, requireAdmin, async (req, res) => {
  try {
    const users = await req.prisma.user.findMany({
      select: { id: true, name: true, email: true, role: true, createdAt: true },
      orderBy: { createdAt: 'desc' }
    });
    res.json({ success: true, data: users });
  } catch (error) {
    res.status(500).json({ success: false, message: 'Gagal mengambil data akun' });
  }
});

// POST /api/users
router.post('/', requireAuth, requireAdmin, [
  body('name').trim().notEmpty().withMessage('Nama wajib diisi'),
  body('email').isEmail().withMessage('Email tidak valid'),
  body('password').isLength({ min: 6 }).withMessage('Password minimal 6 karakter'),
  body('role').isIn(['SUPER_ADMIN', 'ADMIN', 'CASHIER']).withMessage('Role tidak valid')
], async (req, res) => {
  if (handleValidation(req, res)) return;

  try {
    const { name, email, password, role } = req.body;

    // RBAC: Admin biasa hanya berhak membuat akun Kasir
    if (req.user.role === 'ADMIN' && role !== 'CASHIER') {
      return res.status(403).json({
        success: false,
        message: 'Admin hanya berhak membuat akun Kasir (CASHIER).'
      });
    }
    const existing = await req.prisma.user.findUnique({ where: { email } });
    if (existing) {
      return res.status(400).json({ success: false, message: 'Email sudah terdaftar' });
    }

    const userRecord = await admin.auth().createUser({ email, password, displayName: name });
    const user = await req.prisma.user.create({
      data: { id: userRecord.uid, name, email, role }
    });

    await recordAuditLog({
      user: req.user,
      action: 'CREATE_USER',
      target: email,
      details: `Membuat akun baru "${name}" (${email}) dengan role ${role}`,
    });

    res.status(201).json({ success: true, data: { id: user.id, name, email, role } });
  } catch (error) {
    console.error(error);
    if (error.code === 'auth/email-already-exists') {
      res.status(400).json({ success: false, message: 'Email sudah terdaftar di sistem' });
    } else {
      res.status(500).json({ success: false, message: 'Gagal membuat akun' });
    }
  }
});

// PATCH /api/users/:id
router.patch('/:id', requireAuth, requireAdmin, [
  body('name').optional().trim().notEmpty(),
  body('password').optional().isLength({ min: 6 }), body('role').optional().isIn(['SUPER_ADMIN', 'ADMIN', 'CASHIER'])
], async (req, res) => {
  if (handleValidation(req, res)) return;

  try {
    const { name, password, role } = req.body;

    const targetUser = await req.prisma.user.findUnique({ where: { id: req.params.id } });
    if (!targetUser) {
      return res.status(404).json({ success: false, message: 'Pengguna tidak ditemukan' });
    }

    // RBAC: Admin biasa tidak boleh mengedit akun Super Admin
    if (targetUser.role === 'SUPER_ADMIN' && req.user.role !== 'SUPER_ADMIN') {
      return res.status(403).json({
        success: false,
        message: 'Hanya Super Admin yang berhak mengubah data Super Admin.'
      });
    }

    // RBAC: Admin biasa tidak boleh mengubah role ke Admin atau Super Admin
    if (req.user.role === 'ADMIN' && role && role !== 'CASHIER') {
      return res.status(403).json({
        success: false,
        message: 'Admin tidak memiliki hak mengubah role ke Admin atau Super Admin.'
      });
    }
    
    // Update Firebase user if name or password is provided
    const updateData = {};
    if (name) updateData.displayName = name;
    if (password) updateData.password = password;
    
    if (Object.keys(updateData).length > 0) {
      await admin.auth().updateUser(req.params.id, updateData);
    }

    // Update Prisma user
    const data = {};
    if (name) data.name = name; if (role) data.role = role;

    let user;
    if (Object.keys(data).length > 0) {
      user = await req.prisma.user.update({
        where: { id: req.params.id },
        data
      });
    } else {
      user = await req.prisma.user.findUnique({ where: { id: req.params.id } });
    }
    
    await recordAuditLog({
      user: req.user,
      action: 'UPDATE_USER',
      target: user.email,
      details: `Memperbarui akun "${user.name}" (${user.email}), role saat ini: ${user.role}`,
    });

    res.json({ success: true, data: { id: user.id, name: user.name, email: user.email, role: user.role } });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: 'Gagal mengubah akun' });
  }
});

// DELETE /api/users/:id
router.delete('/:id', requireAuth, requireAdmin, async (req, res) => {
  try {
    if (req.params.id === req.user.id) {
      return res.status(400).json({ success: false, message: 'Tidak dapat menghapus akun Anda sendiri' });
    }

    const targetUser = await req.prisma.user.findUnique({ where: { id: req.params.id } });
    if (!targetUser) {
      return res.status(404).json({ success: false, message: 'Pengguna tidak ditemukan' });
    }

    // RBAC: Akun Super Admin dilindungi permanen
    if (targetUser.role === 'SUPER_ADMIN') {
      return res.status(403).json({
        success: false,
        message: 'Akun Super Admin dilindungi dan tidak dapat dihapus.'
      });
    }

    // RBAC: Admin biasa tidak boleh menghapus akun Admin
    if (req.user.role === 'ADMIN' && targetUser.role === 'ADMIN') {
      return res.status(403).json({
        success: false,
        message: 'Admin tidak dapat menghapus sesama akun Admin.'
      });
    }
    await req.prisma.user.delete({
      where: { id: req.params.id }
    });
    await admin.auth().deleteUser(req.params.id);

    await recordAuditLog({
      user: req.user,
      action: 'DELETE_USER',
      target: targetUser.email,
      details: `Menghapus akun "${targetUser.name}" (${targetUser.email}, role: ${targetUser.role})`,
    });

    res.json({ success: true, message: 'Akun berhasil dihapus' });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: 'Gagal menghapus akun' });
  }
});

module.exports = router;

