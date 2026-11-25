const express = require('express');
const prisma = require('../db');
const { requireAuth, requireSuperAdmin } = require('../middleware/auth');

const router = express.Router();

// GET /api/logs - Only SUPER_ADMIN can view system audit logs
router.get('/', requireAuth, requireSuperAdmin, async (req, res, next) => {
  try {
    const { action, search, limit = '100' } = req.query;
    const take = Math.min(Math.max(parseInt(limit, 10) || 100, 1), 500);

    const where = {};
    if (action && action !== 'ALL') {
      where.action = String(action);
    }
    if (search && String(search).trim()) {
      const q = String(search).trim();
      where.OR = [
        { userName: { contains: q } },
        { target: { contains: q } },
        { details: { contains: q } },
        { action: { contains: q } },
      ];
    }

    const logs = await prisma.auditLog.findMany({
      where,
      orderBy: { createdAt: 'desc' },
      take,
    });

    res.json({ success: true, data: logs });
  } catch (err) {
    next(err);
  }
});

module.exports = router;
