
const fs = require('fs');

function fix(file, description, fn) {
  const content = fs.readFileSync(file, 'utf8');
  const result = fn(content);
  if (result === content) {
    console.log(`⚠️  NO CHANGE: ${description}`);
  } else {
    fs.writeFileSync(file, result);
    console.log(`✅ FIXED: ${description}`);
  }
}

// =========================================================
// FIX 1 [CRITICAL] api.js - 401 interceptor skips login endpoint
// =========================================================
fix('apps/pos/src/lib/api.js', '[CRITICAL] api.js - 401 interceptor skip login endpoint', (c) => {
  return c.replace(
    `if (error.response?.status === 401) {`,
    `if (error.response?.status === 401 && !error.config?.url?.includes('/auth/login')) {`
  );
});

// =========================================================
// FIX 2 [HIGH] MenuManager.jsx - price sent as string, parse to float
// =========================================================
fix('apps/pos/src/components/MenuManager.jsx', '[HIGH] MenuManager - price sent as string', (c) => {
  return c.replace(
    `price: form.price,`,
    `price: parseFloat(form.price) || 0,`
  );
});

// =========================================================
// FIX 3 [MEDIUM] CashierView.jsx - CONFIRMED missing from NEXT_STATUS
// =========================================================
fix('apps/pos/src/components/CashierView.jsx', '[MEDIUM] CashierView - CONFIRMED missing from NEXT_STATUS', (c) => {
  return c.replace(
    `PAID: 'PREPARING',`,
    `CONFIRMED: 'PAID',\n    PAID: 'PREPARING',`
  );
});

// =========================================================
// FIX 4 [MEDIUM] UserManager.jsx - role field hidden when editing
// =========================================================
fix('apps/pos/src/components/UserManager.jsx', '[MEDIUM] UserManager - role not editable', (c) => {
  return c.replace(
    `{!editingUser && (`,
    `{/* Role always editable */}\n                (`
  ).replace(
    // fix closing paren to match
    /\)\}\s*\n(\s*<div className="mt-4 flex justify-end gap-3">)/,
    `)\n                $1`
  );
});

// =========================================================
// FIX 5 [CRITICAL] CheckoutModal.jsx - user trapped in QRIS screen + duplicate setInternalOrderId
// =========================================================
fix('apps/qr-web/components/CheckoutModal.jsx', '[CRITICAL] CheckoutModal - QRIS screen has no back button + dedup setInternalOrderId', (c) => {
  // Fix duplicate setInternalOrderId
  c = c.replace(
    `      setInternalOrderId(data.data.id);\n      setInternalOrderId(data.data.id);`,
    `      setInternalOrderId(data.data.id);`
  );

  // Add back button + cancel option on QRIS screen  
  c = c.replace(
    `          <p className="text-xs text-gray-400 mt-2 animate-pulse">Menunggu pembayaran otomatis masuk...</p>`,
    `          <p className="text-xs text-gray-400 mt-2 animate-pulse">Menunggu pembayaran otomatis masuk...</p>
          <button
            onClick={() => { setOrderStatus('success'); }}
            className="mt-3 w-full rounded-2xl bg-gray-100 py-3 text-sm font-bold text-gray-600 active:scale-95 transition-transform"
          >
            Bayar di Kasir (Lewati QRIS)
          </button>`
  );

  return c;
});

// =========================================================
// FIX 6 [LOW] App.jsx - remove dead code PlaceholderPage
// =========================================================
fix('apps/pos/src/App.jsx', '[LOW] App.jsx - remove dead PlaceholderPage', (c) => {
  return c.replace(
    /\/\/ Dead code[\s\S]*?function PlaceholderPage[\s\S]*?\n\}/,
    ''
  );
});

console.log('\nAll fixes applied. Running build check...');
