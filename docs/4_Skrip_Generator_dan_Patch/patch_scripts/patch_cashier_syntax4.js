const fs = require('fs');
let c = fs.readFileSync('apps/pos/src/components/CashierView.jsx', 'utf8');

let lines = c.split('\n');
let newLines = [];
for (let i = 0; i < lines.length; i++) {
    newLines.push(lines[i]);
    if (lines[i].includes('font-semibold text-gray-800') && lines[i].includes('order.orderNumber')) {
        newLines.push(lines[i+1]);
        newLines.push('        </div>');
        newLines.push('        </div>');
        i++;
        // Skip the next line which should be </div>
        if (lines[i+1] && lines[i+1].includes('</div>')) {
            i++;
        }
    }
}

fs.writeFileSync('apps/pos/src/components/CashierView.jsx', newLines.join('\n'));