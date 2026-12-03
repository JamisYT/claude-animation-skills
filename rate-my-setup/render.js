// Renders slides/*.html to out/*.png at 1080x1920 (TikTok photo mode).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

(async () => {
  const dir = path.join(__dirname, 'slides'), out = path.join(__dirname, 'out');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort()) {
    await page.goto('file://' + path.join(dir, f));
    await page.waitForFunction(() => document.body.dataset.ready === '1');
    const png = path.join(out, f.replace('.html', '.png'));
    await page.screenshot({ path: png });
    console.log(png);
  }
  await browser.close();
})();
