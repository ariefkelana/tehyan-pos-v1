const fs = require('fs');
let code = fs.readFileSync('apps/pos/src/components/PrintReceipt.jsx', 'utf8');

const endMarker = '      </div>\n\n      {/* On-screen overlay';
const splitIndex = code.lastIndexOf(endMarker);
if (splitIndex > 0) {
  code = code.substring(0, splitIndex) + '      </div>,\n      document.body\n    )}\n    </>\n  );\n}';
}
fs.writeFileSync('apps/pos/src/components/PrintReceipt.jsx', code);