const fs = require('fs');

try {
    const raw = fs.readFileSync('bAAaE2ACEEfile.enc', 'utf8');
    // Decode logic: Shift -47
    const decoded = raw.split('').map(c => String.fromCharCode(c.charCodeAt(0) - 47)).join('');

    console.log("--- Decoded Source Snippet ---");
    // Print the part with the array
    const start = decoded.indexOf('[');
    const end = decoded.indexOf(']');
    const arrayStr = decoded.substring(start, end + 1);
    console.log(arrayStr);

    const nums = JSON.parse(arrayStr);
    console.log("\n--- Parsed Keycodes ---");
    console.log(nums.join(', '));

    const mapKey = (k) => {
        // Alphanumeric
        if (k >= 48 && k <= 57) return String.fromCharCode(k); // 0-9
        if (k >= 65 && k <= 90) return String.fromCharCode(k); // A-Z

        // Special
        if (k === 219) return '{';
        if (k === 221) return '}';

        // Punctuation
        if (k === 188) return ',';
        if (k === 189) return '-';
        if (k === 190) return '.';
        if (k === 187) return '+'; // or =
        if (k === 186) return ';';
        if (k === 222) return "'";
        if (k === 191) return '/';

        return `[${k}]`;
    };

    const flag = nums.map(mapKey).join('');
    console.log("\n--- Flag Candidate 1 (Standard Layout) ---");
    console.log(flag);

    // Alternative mapping for 187 (=) and 188 (<)
    const mapKeyAlt = (k) => {
        if (k === 187) return '=';
        if (k === 188) return '<';
        return mapKey(k);
    };
    console.log("\n--- Flag Candidate 2 (Alt/Equal) ---");
    console.log(nums.map(mapKeyAlt).join(''));

    // Check specific typoes I might have made
    // 28BBD3B vs 28BBD4B

} catch (e) {
    console.log(e);
}
