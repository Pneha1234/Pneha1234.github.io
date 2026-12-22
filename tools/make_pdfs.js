// Renders the capability statements and CV to PDF: node tools/make_pdfs.js (needs Playwright)
const { chromium } = require('playwright'); const { execSync } = require('child_process'); const path = require('path'); const fs = require('fs');
(async () => {
  const root = path.resolve(__dirname, '..');
  execSync(`python3 -c "import sys,json; sys.path.insert(0,'tools'); import docs; s=json.load(open('src/content/site.json')); open('tools/_cap_en.html','w').write(docs.capability('en',s)); open('tools/_cap_fi.html','w').write(docs.capability('fi',s)); open('tools/_cv.html','w').write(docs.cv(s))"`, { cwd: root });
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [src, out] of [['_cap_en.html', 'neha-pandey-capability-statement.pdf'], ['_cap_fi.html', 'neha-pandey-osaamiskuvaus.pdf'], ['_cv.html', 'neha-pandey-cv.pdf']]) {
    await p.goto('file://' + path.join(root, 'tools', src)); await p.waitForTimeout(300);
    await p.pdf({ path: path.join(root, 'assets/docs', out), format: 'A4', printBackground: true, preferCSSPageSize: true });
    fs.unlinkSync(path.join(root, 'tools', src)); console.log('wrote', out);
  }
  await b.close();
})();
