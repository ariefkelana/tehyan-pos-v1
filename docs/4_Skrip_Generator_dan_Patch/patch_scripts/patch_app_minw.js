const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/App.jsx', 'utf8');

c = c.replace(/<div className=\{\`flex-1 p-4 md:p-6 \$\{activeTab === "cashier" \? "overflow-hidden" : "overflow-y-auto"\}\`\}>/, '<div className={`flex-1 w-full min-w-0 p-4 md:p-6 ${activeTab === "cashier" ? "overflow-hidden" : "overflow-y-auto overflow-x-hidden"}`}>');

fs.writeFileSync('apps/pos/src/App.jsx', c);