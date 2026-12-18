// Render page concepts to PNG at full height. Usage: node render.js [name ...]  (no names = all pages)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'pages');
(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(dir).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
  const b = await chromium.launch();
  for (const n of names) {
    const w = n.startsWith('phone') ? 1800 : 1600;
    const p = await b.newPage({ viewport: { width: w, height: 1000 }, deviceScaleFactor: 1.5 });
    await p.goto('file://' + path.join(dir, n + '.html'));
    await p.waitForTimeout(500);
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    await p.setViewportSize({ width: w, height: Math.max(h, 1000) });
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(dir, n + '.png') });
    await p.close();
    console.log('rendered', n, h);
  }
  await b.close();
})();
