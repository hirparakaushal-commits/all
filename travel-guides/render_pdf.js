// Render a built guide HTML to a mobile PDF with Playwright (Node).
// Usage: node render_pdf.js <in.html> <out.pdf>
// Every .page is a fixed 540 x 960 phone page. The build fails if any page's
// content runs past its bottom padding, so nothing is ever silently cut off.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , input, output] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 540, height: 960 } });
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const problems = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const limit = pg.getBoundingClientRect().bottom - 44; // keep clear of the footer
      let worst = 0;
      pg.querySelectorAll(':scope > *:not(.pf)').forEach(el => {
        if (getComputedStyle(el).position === 'absolute') return; // placed on purpose (cover art)
        const b = el.getBoundingClientRect().bottom;
        if (b > worst) worst = b;
      });
      if (worst > limit + 0.5) out.push(`page ${i + 1} (#${pg.id || '-'}) overflows by ${Math.ceil(worst - limit)}px`);
    });
    const missing = [...document.fonts].filter(f => f.status === 'error').map(f => f.family);
    if (missing.length) out.push('fonts failed to load: ' + [...new Set(missing)].join(', '));
    const imgs = [...document.images].filter(im => !im.complete || im.naturalWidth === 0).map(im => im.getAttribute('src'));
    if (imgs.length) out.push('images failed to load: ' + imgs.join(', '));
    return out;
  });
  await page.pdf({ path: output, width: '540px', height: '960px', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  if (problems.length) { console.error('LAYOUT PROBLEMS:\n  ' + problems.join('\n  ')); process.exit(2); }
  console.log('Layout check passed: no page overflows, all fonts and images loaded.');
})().catch(e => { console.error(e); process.exit(1); });
