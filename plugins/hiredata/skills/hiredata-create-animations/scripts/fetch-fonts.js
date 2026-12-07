// Downloads Inter and Lexend (SIL Open Font License) into <folder>/fonts, for machines where Google Fonts is blocked
// (cloud sandboxes, some company networks). The templates use these files when the Google Fonts stylesheet does not load.
// Usage: node fetch-fonts.js <folder that holds the animation html>
const fs = require('fs'); const path = require('path'); const { spawnSync } = require('child_process');
const dir = path.join(path.resolve(process.argv[2] || '.'), 'fonts');
const base = 'https://raw.githubusercontent.com/google/fonts/main/ofl/';
const files = { 'Inter.ttf': 'inter/Inter%5Bopsz,wght%5D.ttf', 'Lexend.ttf': 'lexend/Lexend%5Bwght%5D.ttf', 'OFL-Inter.txt': 'inter/OFL.txt', 'OFL-Lexend.txt': 'lexend/OFL.txt' };
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  for (const [name, src] of Object.entries(files)) {
    const dest = path.join(dir, name);
    // curl first: it honours HTTPS_PROXY, which Node's fetch does not
    const c = spawnSync('curl', ['-sfL', '-o', dest, base + src]);
    if (c.status !== 0) { const r = await fetch(base + src); if (!r.ok) throw new Error(`${name}: HTTP ${r.status}`); fs.writeFileSync(dest, Buffer.from(await r.arrayBuffer())); }
    console.log('saved', path.join(dir, name));
  }
})().catch(e => { console.error(e.message); process.exit(1); });
