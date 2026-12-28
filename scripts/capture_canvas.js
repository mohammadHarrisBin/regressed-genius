const { chromium: pw } = require('playwright-core');
const chromium = require('@sparticuz/chromium').default;
const fs = require('fs');
const path = require('path');

// Re-export the episode panels at 800 px wide for WEBTOON Canvas.
// Viewport is 400 CSS px at deviceScaleFactor 2, so every capture is exactly 800 px wide
// and text keeps the same relative size as on the site.
(async () => {
  const outDir = process.env.CANVAS_PARTS_DIR || path.join(__dirname, '..', 'art', 'canvas-parts');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await pw.launch({
    executablePath: await chromium.executablePath(),
    args: chromium.args,
    headless: true,
  });
  const ctx = await browser.newContext({
    viewport: { width: 400, height: 900 },
    deviceScaleFactor: 2,
  });
  const page = await ctx.newPage();
  const logs = [];
  page.on('console', m => {
    if (['error', 'warning'].includes(m.type())) logs.push(m.type() + ': ' + m.text());
  });
  page.on('pageerror', e => logs.push('PAGEERR ' + e.message));
  await page.goto(process.env.SITE_URL || 'http://127.0.0.1:3000/index.html?export=1', { waitUntil: 'load' });
  await page.waitForTimeout(2000);
  await page.evaluate(() => document.fonts.ready);

  const ids = ['p01', 'p02', 'p03', 'p04', 'p05', 'p06', 'p07', 'p08', 'p09', 'p10', 'p11', 'p12'];
  for (const id of ids) {
    await page.locator('#' + id).scrollIntoViewIfNeeded();
    await page.waitForTimeout(180);
  }
  await page.locator('#next').scrollIntoViewIfNeeded();
  await page.waitForTimeout(500);
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(400);

  for (const id of ids) {
    await page.locator('#' + id).scrollIntoViewIfNeeded();
    await page.waitForTimeout(180);
    await page.locator('#' + id).screenshot({ path: path.join(outDir, id + '.png') });
  }
  await page.locator('.reboot').scrollIntoViewIfNeeded();
  await page.waitForTimeout(200);
  await page.locator('.reboot').screenshot({ path: path.join(outDir, 'reboot.png') });

  const dims = {};
  for (const name of ids.concat('reboot')) {
    const buf = fs.readFileSync(path.join(outDir, name + '.png'));
    // PNG IHDR: width at bytes 16-19, height at bytes 20-23
    dims[name] = [buf.readUInt32BE(16), buf.readUInt32BE(20)];
  }
  console.log('logs', logs);
  console.log('dims', JSON.stringify(dims));
  await browser.close();
})().catch(e => {
  console.error('ERR', e);
  process.exit(1);
});
