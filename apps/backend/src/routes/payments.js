'use strict';
const express = require('express');
const midtransClient = require('midtrans-client');
const {
  sendWhatsApp,
  buildOrderReceiptMessage,
} = require('../utils/whatsapp');
const router = express.Router();

const coreApi = new midtransClient.CoreApi({
  isProduction: false,
  serverKey: process.env.MIDTRANS_SERVER_KEY || 'SB-Mid-server-YOUR_SANDBOX_KEY',
  clientKey: process.env.MIDTRANS_CLIENT_KEY || 'SB-Mid-client-YOUR_SANDBOX_KEY'
});

router.post('/qris', async (req, res) => {
  try {
    const { orderId } = req.body;
    if (!orderId) return res.status(400).json({ success: false, message: 'orderId is required' });
    const order = await req.prisma.order.findUnique({ where: { id: parseInt(orderId, 10) } });
    if (!order) return res.status(404).json({ success: false, message: 'Order not found' });
    if (order.status === 'PAID') return res.status(400).json({ success: false, message: 'Order is already paid' });

    const midtransOrderId = 'ORDER-' + order.id + '-' + Date.now();
    const parameter = {
      payment_type: 'gopay',
      transaction_details: { order_id: midtransOrderId, gross_amount: Math.round(Number(order.totalAmount)) },
      custom_field1: order.id.toString()
    };

    const response = await coreApi.charge(parameter);
    if (response.status_code === '201') {
      const qrUrl = response.actions?.find(a => a.name === 'generate-qr-code')?.url;
      await req.prisma.payment.upsert({
        where: { orderId: order.id },
        update: { method: 'QRIS', amount: order.totalAmount, transactionId: midtransOrderId, status: 'UNPAID' },
        create: { orderId: order.id, method: 'QRIS', amount: order.totalAmount, transactionId: midtransOrderId, status: 'UNPAID' }
      });
      res.json({ success: true, qrUrl, midtransOrderId });
    } else {
      res.status(500).json({ success: false, message: 'Gagal membuat QRIS', error: response });
    }
  } catch (err) {
    res.status(500).json({ success: false, message: err.message });
  }
});

router.post('/webhook', express.json(), async (req, res) => {
  try {
    const notification = await coreApi.transaction.notification(req.body);
    let internalOrderId = notification.custom_field1 ? parseInt(notification.custom_field1, 10) : null;
    if (!internalOrderId && notification.order_id && String(notification.order_id).startsWith('ORDER-')) {
      const parts = String(notification.order_id).split('-');
      if (parts[1]) internalOrderId = parseInt(parts[1], 10);
    }

    if (!internalOrderId) return res.status(200).send('OK');

    const transactionStatus = notification.transaction_status;
    const fraudStatus = notification.fraud_status;

    let paymentStatus = 'UNPAID';
    if (transactionStatus === 'capture' || transactionStatus === 'settlement') {
      if (fraudStatus !== 'challenge') paymentStatus = 'PAID';
    }

    if (paymentStatus === 'PAID') {
      const { payment, order } = await req.prisma.$transaction(async (tx) => {
        const p = await tx.payment.upsert({
          where: { orderId: internalOrderId },
          update: { method: 'QRIS', status: 'PAID', paidAt: new Date() },
          create: { orderId: internalOrderId, method: 'QRIS', amount: notification.gross_amount || 0, status: 'PAID', paidAt: new Date() }
        });
        const o = await tx.order.update({
          where: { id: internalOrderId },
          data: { status: 'PAID' },
          include: {
            table: true,
            items: { include: { product: true } }
          }
        });
        return { payment: p, order: o };
      });

      req.io.to('cashier-room').emit('order:updated', { id: internalOrderId, status: 'PAID' });
      if (order?.tableId) req.io.to('table-' + order.tableId).emit('order:paid', { id: internalOrderId });

      // ── Kirim E-Receipt Otomatis via Fonnte WhatsApp ke Pelanggan ──
      if (order && order.customerWa) {
        try {
          const receipt = buildOrderReceiptMessage(order, payment);
          await sendWhatsApp(order.customerWa, receipt);
          console.log(`[QRIS Webhook] E-Receipt WhatsApp berhasil dikirim ke +${order.customerWa}`);
        } catch (waErr) {
          console.error('[QRIS Webhook] Gagal mengirim WA E-Receipt:', waErr.message);
        }
      }
    }
    res.status(200).send('OK');
  } catch (err) {
    console.error('[Midtrans Webhook Error]:', err);
    res.status(500).send('Error');
  }
});

/**
 * POST /api/payments/simulate-success
 * Helper untuk testing pembayaran QRIS berhasil & verifikasi pengiriman struk Fonnte
 */
router.post('/simulate-success', async (req, res) => {
  try {
    const { orderId } = req.body;
    if (!orderId) return res.status(400).json({ success: false, message: 'orderId is required' });

    const internalOrderId = parseInt(orderId, 10);
    const { payment, order } = await req.prisma.$transaction(async (tx) => {
      const existingOrder = await tx.order.findUnique({ where: { id: internalOrderId } });
      if (!existingOrder) throw new Error('Order not found');

      const p = await tx.payment.upsert({
        where: { orderId: internalOrderId },
        update: { method: 'QRIS', status: 'PAID', paidAt: new Date() },
        create: { orderId: internalOrderId, method: 'QRIS', amount: existingOrder.totalAmount, status: 'PAID', paidAt: new Date() }
      });
      const o = await tx.order.update({
        where: { id: internalOrderId },
        data: { status: 'PAID' },
        include: {
          table: true,
          items: { include: { product: true } }
        }
      });
      return { payment: p, order: o };
    });

    req.io.to('cashier-room').emit('order:updated', { id: internalOrderId, status: 'PAID' });
    if (order?.tableId) req.io.to('table-' + order.tableId).emit('order:paid', { id: internalOrderId });

    let waResult = null;
    if (order && order.customerWa) {
      try {
        const receipt = buildOrderReceiptMessage(order, payment);
        waResult = await sendWhatsApp(order.customerWa, receipt);
      } catch (waErr) {
        waResult = { success: false, error: waErr.message };
      }
    }

    res.json({
      success: true,
      message: 'Simulasi QRIS Lunas berhasil!',
      data: { orderId: internalOrderId, status: order.status, waResult }
    });
  } catch (err) {
    res.status(500).json({ success: false, message: err.message });
  }
});

module.exports = router;