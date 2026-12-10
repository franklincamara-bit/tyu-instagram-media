const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const c of ['titulo','c1','c2','c3','c4','c5','fim']) {
    await p.goto('file://' + __dirname + '/cartelas.html?c=' + c);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: __dirname + '/cards/' + c + '.png' });
  }
  await b.close();
})();
