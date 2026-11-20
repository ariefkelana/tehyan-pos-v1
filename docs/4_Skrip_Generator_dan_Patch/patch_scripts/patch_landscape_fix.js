const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/CashierView.jsx', 'utf8');

c = c.replace(/<div className="flex-1 overflow-y-auto scrollbar-thin px-6 py-4">/, '<div className="flex-1 overflow-y-auto scrollbar-thin px-6 py-4 min-h-0">');
c = c.replace(/<ul className="flex-1 overflow-y-auto scrollbar-thin divide-y">/, '<ul className="flex-1 overflow-y-auto scrollbar-thin divide-y min-h-0">');

fs.writeFileSync('apps/pos/src/components/CashierView.jsx', c);