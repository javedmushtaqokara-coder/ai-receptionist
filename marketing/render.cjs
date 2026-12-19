// Render framework.html frame by frame, or a few preview stills.
// Usage: node render.cjs <html> <outdir> <fps> <seconds> [t1,t2,... for stills]
const { chromium } = require('playwright');
const path = require('path');
const [html, outdir, fps, secs, stills] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  if (stills) {
    for (const t of stills.split(',').map(Number)) {
      await page.evaluate((t) => window.render(t), t);
      await page.screenshot({ path: `${outdir}/still_${t}.png` });
    }
  } else {
    const n = Math.round(+fps * +secs);
    for (let i = 0; i < n; i++) {
      await page.evaluate((t) => window.render(t), i / +fps);
      await page.screenshot({ path: `${outdir}/f_${String(i).padStart(5, '0')}.png` });
      if (i % 150 === 0) console.log('frame', i, '/', n);
    }
  }
  await browser.close();
})();
