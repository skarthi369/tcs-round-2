const fs = require('fs');

const raw = fs.readFileSync('bAAaE2ACEEfile.enc', 'utf8');
const decoded = raw.split('').map(c => String.fromCharCode(c.charCodeAt(0) - 47)).join('');

const allNums = decoded.match(/\d+/g).map(Number);

// Find first occurrence of 221 (closing brace '}')
const endIdx = allNums.indexOf(221);

// Take all numbers from start to first 221 (inclusive)
const flagNums = allNums.slice(0, endIdx + 1);

// Filter out control codes (< 48 except 219 for '{')
// Valid keycodes: 48-57 (0-9), 65-90 (A-Z), 189/173 (-), 187 (+), 219 ({), 221 (}), 95 (_)
const validCodes = flagNums.filter(n =>
    (n >= 48 && n <= 90) ||
    n === 189 || n === 173 || n === 187 ||
    n === 219 || n === 221 || n === 95
);

console.log('Valid keycodes:', validCodes.join(', '));

const kc = {
    48: '0', 49: '1', 50: '2', 51: '3', 52: '4', 53: '5', 54: '6', 55: '7', 56: '8', 57: '9',
    65: 'A', 66: 'B', 67: 'C', 68: 'D', 69: 'E', 70: 'F', 71: 'G', 72: 'H', 73: 'I', 74: 'J',
    75: 'K', 76: 'L', 77: 'M', 78: 'N', 79: 'O', 80: 'P', 81: 'Q', 82: 'R', 83: 'S', 84: 'T',
    85: 'U', 86: 'V', 87: 'W', 88: 'X', 89: 'Y', 90: 'Z',
    219: '{', 221: '}', 189: '-', 187: '+', 173: '-', 95: '_'
};

console.log('\n=== FLAG ===');
const flag = validCodes.map(n => kc[n]).join('');
console.log(flag);
