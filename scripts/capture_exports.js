const { chromium: pw } = require('playwright-core');
const chromium = require('@sparticuz/chromium').default;
const fs = require('fs');
(async () => {
  const path = require('path');
  const outDir = process.env.EXPORT_DIR || path.join(__dirname, '..', 'art', 'export');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await pw.launch({ executablePath: await chromium.executablePath(), args: chromium.args, headless: true });
  const ctx = await browser.newContext({ viewport: { width: 400, height: 900 }, deviceScaleFactor: 2.7 });
  const page = await ctx.newPage();
  const logs=[]; page.on('console', m=>{ if(['error','warning'].includes(m.type())) logs.push(m.type()+': '+m.text()); }); page.on('pageerror', e=>logs.push('PAGEERR '+e.message));
  await page.goto(process.env.SITE_URL || 'http://127.0.0.1:3000/index.html?export=1', { waitUntil: 'load' });
  await page.waitForTimeout(2000);
  await page.evaluate(() => document.fonts.ready);
  // Walk the whole strip so lazy images and fonts are fully loaded before capture.
  const ids = ['p01','p02','p03','p04','p05','p06','p07','p08','p09','p10','p11','p12'];
  for (const id of ids) {
    await page.locator('#'+id).scrollIntoViewIfNeeded();
    await page.waitForTimeout(180);
  }
  await page.locator('#next').scrollIntoViewIfNeeded();
  await page.waitForTimeout(500);
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(400);
  await page.locator('.export-cover').screenshot({ path: outDir + '/cover.png' });
  for (const id of ids) {
    await page.locator('#'+id).scrollIntoViewIfNeeded();
    await page.waitForTimeout(180);
    await page.locator('#'+id).screenshot({ path: outDir + '/' + id + '.png' });
  }
  await page.locator('.reboot').scrollIntoViewIfNeeded();
  await page.waitForTimeout(200);
  await page.locator('.reboot').screenshot({ path: outDir + '/reboot.png' });
  await page.locator('#next').scrollIntoViewIfNeeded();
  await page.waitForTimeout(300);
  await page.locator('#next').screenshot({ path: outDir + '/endcard.png' });
  console.log('logs', logs);
  await browser.close();
  console.log(fs.readdirSync(outDir).sort().join(' '));
})().catch(e => { console.error('ERR', e); process.exit(1); });
