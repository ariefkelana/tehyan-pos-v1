const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/MenuManager.jsx', 'utf8');

c = c.replace(/className="overflow-hidden rounded-xl border border-gray-100 bg-white shadow-sm"/, 'className="overflow-x-auto rounded-xl border border-gray-100 bg-white shadow-sm"');
c = c.replace(/className="w-full text-sm"/, 'className="w-full text-sm min-w-[700px]"'); // Ensure table doesn't squish too much

fs.writeFileSync('apps/pos/src/components/MenuManager.jsx', c);