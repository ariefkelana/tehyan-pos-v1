const { PrismaClient } = require('@prisma/client');

const prisma = new PrismaClient();

/**
 * Record an audit log entry without blocking or failing the main request.
 * @param {Object} params
 * @param {Object} [params.user] - Authenticated user object (req.user)
 * @param {string} params.action - Action identifier (e.g. 'CREATE_USER', 'CANCEL_ORDER')
 * @param {string} [params.target] - Target entity or identifier (e.g. email, orderNumber, menu name)
 * @param {string} [params.details] - Human-readable description of the action
 */
async function recordAuditLog({ user, action, target = null, details = null }) {
  try {
    await prisma.auditLog.create({
      data: {
        userId: user?.id || null,
        userName: user?.name || user?.email || 'System',
        userRole: user?.role || 'SYSTEM',
        action,
        target: target ? String(target).slice(0, 191) : null,
        details: details ? String(details) : null,
      },
    });
  } catch (err) {
    console.error('[AuditLog] Failed to record log:', err.message);
  }
}

module.exports = { recordAuditLog };
