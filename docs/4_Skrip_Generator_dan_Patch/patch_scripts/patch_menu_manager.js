const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/MenuManager.jsx', 'utf8');

c = c.replace(/    deleteProduct,\r?\n  } = useProducts\(\);/, "    deleteProduct,\n    fetchAll,\n  } = useProducts();");

fs.writeFileSync('apps/pos/src/components/MenuManager.jsx', c);