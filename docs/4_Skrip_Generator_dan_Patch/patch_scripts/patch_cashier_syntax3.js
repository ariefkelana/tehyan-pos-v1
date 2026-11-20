const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/CashierView.jsx', 'utf8');

const target = `          <p className="text-sm text-gray-500">Meja {order.table?.number ?? '???'}</p>
        </div>
        <span`;

const replacement = `          <p className="text-sm text-gray-500">Meja {order.table?.number ?? '???'}</p>
        </div>
        </div>
        <span`;

c = c.replace(target, replacement);

fs.writeFileSync('apps/pos/src/components/CashierView.jsx', c);