const fs = require('fs');

// Read and decode with -47 shift
try {
    const raw = fs.readFileSync('bAAaE2ACEEfile.enc', 'utf8');
    const decoded = raw.split('').map(c => String.fromCharCode(c.charCodeAt(0) - 47)).join('');

    // Extract ALL numbers
    const nums = decoded.match(/\d+/g).map(Number);

    // Keycode map
    const keyCodeMap = {
        48: '0', 49: '1', 50: '2', 51: '3', 52: '4', 53: '5', 54: '6', 55: '7', 56: '8', 57: '9',
        65: 'A', 66: 'B', 67: 'C', 68: 'D', 69: 'E', 70: 'F', 71: 'G', 72: 'H', 73: 'I', 74: 'J',
        75: 'K', 76: 'L', 77: 'M', 78: 'N', 79: 'O', 80: 'P', 81: 'Q', 82: 'R', 83: 'S', 84: 'T',
        85: 'U', 86: 'V', 87: 'W', 88: 'X', 89: 'Y', 90: 'Z',
        219: '{', 221: '}', 189: '-', 173: '-', 187: '+', 61: '+', 188: ',', 190: '.', 186: ':', 191: '/'
    };

    // Filter valid
    const validNums = nums.filter(n => keyCodeMap[n] !== undefined);

    // Assemble
    const flag = validNums.map(n => keyCodeMap[n]).join('');

    console.log("Re-solved Press to Reveal Flag:");
    console.log(flag);

} catch (e) {
    console.log("Error reading file:", e.message);
}
