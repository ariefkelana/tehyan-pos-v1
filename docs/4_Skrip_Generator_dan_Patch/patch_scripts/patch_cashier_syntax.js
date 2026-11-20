const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/CashierView.jsx', 'utf8');

c = c.replace(/<p className="text-sm text-gray-500">Meja \{order\.table\?\.number \?\? '\?\?\?'\}<\/p>\r?\n\s*<\/div>/, '<p className="text-sm text-gray-500">Meja {order.table?.number ?? \'?\'}</p>\n        </div>\n        </div>');

fs.writeFileSync('apps/pos/src/components/CashierView.jsx', c);