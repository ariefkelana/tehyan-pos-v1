const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/CashierView.jsx', 'utf8');

c = c.replace(/<OrderDetail\r?\n\s*order=\{selectedOrder\}/, `<OrderDetail\n            onClose={() => setSelectedOrder(null)}\n            order={selectedOrder}`);

c = c.replace(/function OrderDetail\(\{ order, onUpdateStatus, updatingId, onOpenPayment \}\) \{/, `function OrderDetail({ order, onUpdateStatus, updatingId, onOpenPayment, onClose }) {`);

c = c.replace(/<div className="flex items-center justify-between border-b px-6 py-4">\r?\n\s*<div>\r?\n\s*<h2/, `<div className="flex items-center justify-between border-b px-4 md:px-6 py-4">\n        <div className="flex items-center gap-3">\n          <button onClick={onClose} className="md:hidden flex h-8 w-8 items-center justify-center rounded-full bg-gray-100 text-gray-500 hover:bg-gray-200 transition-colors">\n            <i className="fa-solid fa-chevron-left"></i>\n          </button>\n          <div>\n          <h2`);

fs.writeFileSync('apps/pos/src/components/CashierView.jsx', c);