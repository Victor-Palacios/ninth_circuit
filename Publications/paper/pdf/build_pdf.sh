#!/usr/bin/env bash
# Build a PDF preview of the working paper: draft.md -> HTML (pandoc) -> PDF (Chromium via Playwright).
# Placeholders are highlighted: [AUTHOR ...] in yellow, [VERIFY ...] in blue.
set -euo pipefail
cd "$(dirname "$0")"
pandoc ../draft.md -f gfm -t html5 -o body.html
python3 - <<'PY'
import re, datetime
body = open("body.html", encoding="utf-8").read()
body = re.sub(r"\[(AUTHOR|Draft note)([^\[\]]*)\]", lambda m: f'<mark class="author">[{m.group(1)}{m.group(2)}]</mark>', body)
body = re.sub(r"\[VERIFY([^\[\]]*)\]", lambda m: f'<mark class="verify">[VERIFY{m.group(1)}]</mark>', body)
# Title first, then the working-paper banner in place of the draft's status lines.
m = re.search(r"<h1[^>]*>.*?</h1>", body, re.S)
title, rest = m.group(0), body[m.end():]
date = datetime.date.today().strftime("%B %-d, %Y")
banner = (f'<div class="banner">Working paper, preview of {date}. Not peer reviewed. '
          'Results are provisional until the coders\' second follow-up round is complete.</div>'
          '<div class="legend"><mark class="author">[AUTHOR]</mark> needs the author\'s input &nbsp;·&nbsp; '
          '<mark class="verify">[VERIFY]</mark> to be checked against a primary source</div>')
html = ('<!doctype html><html><head><meta charset="utf-8"><title>Working paper preview</title>'
        '<link rel="stylesheet" href="paper.css"></head><body>' + title + banner + rest + '</body></html>')
open("paper.html", "w", encoding="utf-8").write(html)
PY
node - <<'JS'
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + process.cwd() + '/paper.html', { waitUntil: 'networkidle' });
  await page.pdf({
    path: 'preview.pdf', format: 'Letter', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7.5pt;width:100%;text-align:center;color:#777;font-family:Inter,sans-serif">Working paper · not peer reviewed</div>',
    footerTemplate: '<div style="font-size:8pt;width:100%;text-align:center;color:#555;font-family:Inter,sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  await browser.close();
})();
JS
rm -f body.html paper.html
echo "Wrote $(pwd)/preview.pdf"
