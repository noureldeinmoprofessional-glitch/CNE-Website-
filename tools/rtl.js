// Mirror CSS for right-to-left pages. stdin: JSON array of CSS strings; stdout: JSON array of mirrored CSS.
// Used by tools/build_arabic.py. Needs rtlcss: npm install --prefix tools
const rtlcss = require('rtlcss');
let input = '';
process.stdin.on('data', c => input += c).on('end', () => {
  const out = JSON.parse(input).map(css => rtlcss.process(css));
  process.stdout.write(JSON.stringify(out));
});
