const fs = require('fs');

try {
    const raw = fs.readFileSync('bAAaE2ACEEfile.enc', 'utf8');
    const decoded = raw.split('').map(c => String.fromCharCode(c.charCodeAt(0) - 47)).join('');

    fs.writeFileSync('decoded_press.js', decoded);
    console.log("Decoded content dumped to decoded_press.js");

} catch (e) {
    console.log(e);
}
