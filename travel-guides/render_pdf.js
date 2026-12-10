// Render a built guide HTML to a mobile PDF with Playwright (Node).
// Usage: node render_pdf.js <in.html> <out.pdf> "<footer left text>"
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , input, output, footerText] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  const footer =
    '<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5px;color:#7a8794;' +
    'padding:0 32px;display:flex;justify-content:space-between;">' +
    `<span>${footerText}</span>` +
    '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>';
  await page.pdf({
    path: output, width: '540px', height: '960px', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: footer,
    preferCSSPageSize: true,
  });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
