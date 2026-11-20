const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/MenuManager.jsx', 'utf8');

c = c.replace(/<form onSubmit=\{handleSubmit\} className="p-6 space-y-4">/, '<form onSubmit={handleSubmit} className="p-6 space-y-4 max-h-[75vh] overflow-y-auto no-scrollbar">');

fs.writeFileSync('apps/pos/src/components/MenuManager.jsx', c);