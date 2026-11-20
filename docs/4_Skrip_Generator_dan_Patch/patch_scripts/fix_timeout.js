const fs = require('fs');
let code = fs.readFileSync('apps/backend/src/routes/api.js', 'utf8');
code = code.replace(/return newOrder;\s*\}\);/g, 'return newOrder; }, { maxWait: 10000, timeout: 20000 });');
code = code.replace(/return newPayment;\s*\}\);/g, 'return newPayment; }, { maxWait: 10000, timeout: 20000 });');
fs.writeFileSync('apps/backend/src/routes/api.js', code);