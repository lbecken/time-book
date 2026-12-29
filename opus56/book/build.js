// node build.js <name> chapterFile...   ->  build/<name>.html and dist/<name>.pdf
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const core = require('./lib/core'); const [, , name, ...files] = process.argv;
const faces = fs.readdirSync(__dirname + '/fonts').filter(f => f.endsWith('.ttf')).map(f => {
  const m = f.match(/^(Archivo)-(\d+)-(\d+)(i?)-([a-z-]+)\.ttf$/) || f.match(/^(SerifD?)-()(\d+)(i?)-([a-z-]+)\.ttf$/);
  const R = { latin: 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD', 'latin-ext': 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113', greek: 'U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF' }[m[5]];
  return `@font-face{font-family:${m[1].replace("SerifD","BookDisplay").replace("Serif","BookSerif")};src:url(../fonts/${f});font-weight:${m[3]};${m[2] ? `font-stretch:${m[2]}%;` : ''}font-style:${m[4] ? 'italic' : 'normal'};unicode-range:${R}}`;
}).join('\n');
(async () => {
  const pages = []; for (const f of files) { const m = require('./chapters/' + f); pages.push(...(typeof m === 'function' ? m(pages) : m)); }
  fs.mkdirSync(__dirname + '/build', { recursive: true });
  const html = `<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>The Unstoppable River</title><base href="../"><style>${faces.replace(/\.\.\/fonts/g, 'fonts')}</style><link rel="stylesheet" href="styles/book.css"><body>${pages.join('\n')}</body></html>`;
  const out = `${__dirname}/build/${name}.html`; fs.writeFileSync(out, process.env.LIGHT ? html.replace(/(src|href)="images\//g, '$1="build/light/') : html);
  const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('requestfailed', r => errs.push('missing ' + r.url())); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await p.goto('file://' + out, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
  // layout audit: overflow outside the page's text area, clipped boxes, colliding text blocks
  const audit = await p.evaluate(() => {
    const mm = 96 / 25.4, bad = [];
    for (const pg of document.querySelectorAll('.page')) {
      const P = pg.getBoundingClientRect(), n = pg.dataset.n, folio = !!pg.querySelector('.folio'), lim = P.bottom - (folio ? 15.5 : 5) * mm;
      const leaves = [...pg.querySelectorAll('p,h1,h2,h3,h4,.cap,.lead,.quote,.q,.ref,.big,.eq,.pause,td,th,.t0,.by')].filter(e => !e.closest('.folio') && !e.closest('svg') && e.textContent.trim() && !e.closest('[data-ok]'));
      for (const e of leaves) for (const r of e.getClientRects()) { if (r.width < 1) continue;
        if (r.bottom > lim + 1 || r.top < P.top + 3 * mm || r.left < P.left + 4 * mm || r.right > P.right - 4 * mm) { bad.push(`p${n} out of area: "${e.textContent.trim().slice(0, 50)}" b=${((r.bottom - P.top) / mm).toFixed(0)}mm r=${((r.right - P.left) / mm).toFixed(0)}mm`); break; } }
      const boxes = leaves.filter(e => !leaves.some(o => o !== e && e.contains(o))).flatMap(e => [...e.getClientRects()].filter(r => r.width > 2 && r.height > 2).map(r => ({ e, r })));
      const seen = new Set();
      for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) { const a = boxes[i], b = boxes[j]; if (a.e === b.e || a.e.contains(b.e) || b.e.contains(a.e)) continue;
        const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
        if (w > 4 && h > 5) { const k = a.e.textContent.slice(0, 20) + b.e.textContent.slice(0, 20); if (!seen.has(k)) { seen.add(k); bad.push(`p${n} overlap: "${a.e.textContent.trim().slice(0, 40)}" × "${b.e.textContent.trim().slice(0, 40)}"`); } } }
      for (const t of pg.querySelectorAll('svg text')) { if (t.closest('.folio') || t.closest('[data-ok]')) continue; const r = t.getBoundingClientRect(); if (r.width && (r.left < P.left + 3 * mm || r.right > P.right - 3 * mm)) bad.push(`p${n} svg text off page: "${t.textContent.slice(0, 40)}"`); }
      for (const svg of pg.querySelectorAll('svg')) { if (svg.closest('.folio') || svg.closest('[data-ok]')) continue; const ts = [...svg.querySelectorAll('text')].map(t => [t, t.getBoundingClientRect()]).filter(x => x[1].width);
        for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++) { const a = ts[i][1], b = ts[j][1]; const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top); if (w > 2 && h > Math.min(a.height, b.height) * .35) bad.push(`p${n} svg labels collide: "${ts[i][0].textContent.slice(0, 30)}" × "${ts[j][0].textContent.slice(0, 30)}"`); } }
      for (const im of pg.querySelectorAll('img')) if (!im.naturalWidth) bad.push(`p${n} broken image ${im.src}`);
    } return bad; });
  await p.pdf({ path: `${__dirname}/build/${name}.raw.pdf`, preferCSSPageSize: true, printBackground: true, outline: false, tagged: true });
  const titles = pages.map(h => [h.match(/data-n="(\d+)"/)[1], h.match(/data-title="([^"]*)"/)[1]]).map(([n, t], i) => ({ i, n: +n, t })); fs.writeFileSync(`${__dirname}/build/${name}.json`, JSON.stringify({ titles, images: [...core.used.keys()] }));
  await b.close(); console.log(pages.length, 'pages;', errs.length, 'load errors;', audit.length, 'layout warnings'); [...errs, ...audit].forEach(x => console.log(' -', x));
})();
