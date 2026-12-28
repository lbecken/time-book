// kit.js: short names for the building blocks used from Part 2 onward. All lengths in millimetres.
const K = require('./core'); const { page, stretch, img, half, T, TT, scaleBar, dot, eternal, RAY } = K;
const h2 = (t, st = '') => `<h2 style="grid-column:1/13;font-size:40pt;line-height:38pt;${st}">${t}</h2>`;
const h3 = (t, st = '') => `<h3 style="font-size:14pt;line-height:17pt;${st}">${t}</h3>`;
const P = (...a) => a.map(x => `<p>${x}</p>`).join('');
const cell = (a, b, html, st = '') => `<div style="grid-column:${a}/${b};${st}">${html}</div>`;
const cols = (a, b, html, st = '') => `<div class="cols2" style="grid-column:${a}/${b};${st}">${html}</div>`;
const cap = (b, t, st = '') => `<p class="cap" style="margin-top:2mm;${st}"><b>${b}</b> ${t}</p>`;
const svg = (w, h, s, st = '', at = '') => `<svg viewBox="0 0 ${w} ${h}" style="display:block;width:100%;height:auto;${st}" ${at}>${s}</svg>`;
const fig = (a, b, g, c = '', st = '') => cell(a, b, `<div class="fig">${g}</div>${c}`, st);
const photo = (a, b, h, id, pos = '50% 50%', c = '', st = '') => cell(a, b, `<div style="height:${h}mm">${img(id, `object-fit:cover;object-position:${pos}`)}</div>${c}`, st);
const box = (a, b, tag, t, html, st = '') => `<div class="box" style="grid-column:${a}/${b};${st}"><span class="tag">${tag}</span>${t ? `<h3>${t}</h3>` : ''}${html}</div>`;
const maths = s => `<p style="font:italic 400 14pt/19pt BookSerif;margin:2mm 0">${s}</p>`;
const pause = (a, b, t, sz = 21, st = '') => `<div style="grid-column:${a}/${b};border-left:1.2mm solid var(--c);padding-left:5mm;${st}"><span class="tag k">Pause</span><div class="pause" style="font-size:${sz}pt;line-height:${(sz * 1.26).toFixed(1)}pt">${t}</div></div>`;
const quote = (a, b, q, by, sz = 21, st = '') => cell(a, b, `<div class="quote" style="font-size:${sz}pt;line-height:${(sz * 1.28).toFixed(1)}pt">${q}</div><div class="by" style="margin-top:2mm">${by}</div>`, `border-top:.35mm solid var(--c);padding-top:4mm;${st}`);
const table = (rows, o = {}) => `<table class="tn" style="font-size:${o.s || 9.4}pt;line-height:${((o.s || 9.4) * 1.38).toFixed(1)}pt;${o.st || ''}">${o.head ? `<tr>${o.head.map(x => `<th>${x}</th>`).join('')}</tr>` : ''}${rows.map(r => `<tr>${r.map((c, i) => `<td ${o.w && o.w[i] ? `style="width:${o.w[i]}mm"` : ''}>${i || o.nob ? c : `<b>${c}</b>`}</td>`).join('')}</tr>`).join('')}</table>`;
const sect = (n, part, html, o = {}) => page(n, part, `<div class="body" style="row-gap:${o.gap || 6}mm;${o.bst || ''}">${html}</div>`, o);
// a band of picture or colour that runs to the page edges at the top of a page
const top = (n, h, html, st = '') => `<div style="grid-column:1/13;margin:-15mm ${n % 2 ? '-15mm 0 -19mm' : '-19mm 0 -15mm'};height:${h}mm;position:relative;overflow:hidden;${st}">${html}</div>`;
const full = (s, at = 'data-ok') => `<svg viewBox="0 0 250 300" class="abs" style="left:0;top:0;width:250mm;height:300mm" ${at}>${s}</svg>`;
// chapter opener, right-hand page
const openR = (n, part, run, lines, lead, text, bar, o = {}) => page(n, part, `<div style="font:800 ${o.sz || 92}pt/${o.lh || Math.round((o.sz || 92) * .83)}pt Archivo;letter-spacing:-.03em;margin:6mm 0 0 -1.4mm;white-space:nowrap">${lines.map(l => stretch(...l)).join('<br>')}</div>
<p class="lead" style="margin-top:${o.lm || 12}mm;width:200mm">${lead}</p><div class="cols2" style="margin-top:9mm;column-gap:8mm;font-size:11.4pt;line-height:16pt">${text}</div>
${scaleBar(bar[0], bar[1], '<b>This chapter’s share of time:</b> ' + bar[2], 'position:absolute;left:19mm;right:15mm;bottom:25mm')}`, { run, ...o });
// part opener: two pages over one picture
const partOpen = (k, id, C, lines, caption, lead, o = {}) => [page(C.a, k, `${half(id, 'L', o.pos)}${o.shadeL || ''}<div class="abs" style="left:13mm;top:9mm;color:#fff;font:800 300pt/250pt Archivo;letter-spacing:-.05em;font-stretch:62%">${k}</div>
<div class="abs onp" style="left:15mm;bottom:23mm;width:${o.cw || 86}mm;${o.cst || ''}"><p class="cap" style="color:#fff">${caption}</p></div>`, { cls: 'full onphoto dark', noTab: true, title: `Part ${k} ${C.t}` }),
page(C.a + 1, k, `${half(id, 'R', o.pos)}${o.shadeR || ''}<div class="abs onp" style="right:15mm;top:16mm;width:216mm;text-align:right;font:800 82pt/70pt Archivo;letter-spacing:-.03em">${lines.map(l => stretch(...l)).join('<br>')}</div>
<div class="abs onp" style="right:15mm;bottom:25mm;width:112mm;background:rgba(9,11,22,.84);padding:8mm 9mm"><p class="lead" style="font-size:15.5pt;line-height:21pt">${lead}</p>
<div style="margin-top:6mm">${C.ch.map(([n, t, p]) => `<div style="display:flex;gap:4mm;font:600 11pt/14pt Archivo;padding:1.7mm 0;border-top:.2mm solid rgba(255,255,255,.35)"><span class="t0" style="width:5mm;color:${o.num || '#f0b64a'}">${n}</span><span class="t0" style="flex:1">${t}</span><span class="tn">${p}</span></div>`).join('')}</div></div>`, { cls: 'full onphoto dark', noTab: true })];
// small drawing helpers
const n2 = v => +v.toFixed(2); const pol = (cx, cy, r, deg) => { const a = (deg - 90) * Math.PI / 180; return [n2(cx + r * Math.cos(a)), n2(cy + r * Math.sin(a))]; };
const arc = (cx, cy, r, a, b) => { const [x, y] = pol(cx, cy, r, a), [u, v] = pol(cx, cy, r, b); return `M${x} ${y}A${r} ${r} 0 ${Math.abs(b - a) > 180 ? 1 : 0} ${b > a ? 1 : 0} ${u} ${v}`; };
const path = (d, st = 'var(--ink)', w = .35, f = 'none', x = '') => `<path d="${d}" stroke="${st}" stroke-width="${w}" fill="${f}" ${x}/>`;
const line = pts => 'M' + pts.map(p => `${n2(p[0])} ${n2(p[1])}`).join('L');
const smooth = pts => { let d = `M${n2(pts[0][0])} ${n2(pts[0][1])}`; for (let i = 0; i < pts.length - 1; i++) { const a = pts[i - 1] || pts[i], b = pts[i], c = pts[i + 1], e = pts[i + 2] || c; d += `C${n2(b[0] + (c[0] - a[0]) / 6)} ${n2(b[1] + (c[1] - a[1]) / 6)} ${n2(c[0] - (e[0] - b[0]) / 6)} ${n2(c[1] - (e[1] - b[1]) / 6)} ${n2(c[0])} ${n2(c[1])}`; } return d; };
const C = (x, y, r, f = 'var(--ink)', x2 = '') => `<circle cx="${n2(x)}" cy="${n2(y)}" r="${r}" fill="${f}" ${x2}/>`;
const B = (x, y, w, h, f = 'var(--c)', x2 = '') => `<rect x="${n2(x)}" y="${n2(y)}" width="${n2(w)}" height="${n2(h)}" fill="${f}" ${x2}/>`;
const arrow = (x1, y1, x2, y2, c = 'var(--ink)', w = .45, h = 2.4) => { const a = Math.atan2(y2 - y1, x2 - x1), q = (s, l) => `${n2(x2 - l * Math.cos(a - s))} ${n2(y2 - l * Math.sin(a - s))}`; return `<path d="M${n2(x1)} ${n2(y1)}L${n2(x2 - h * .8 * Math.cos(a))} ${n2(y2 - h * .8 * Math.sin(a))}" stroke="${c}" stroke-width="${w}" fill="none"/><path d="M${n2(x2)} ${n2(y2)}L${q(.42, h)}L${q(-.42, h)}Z" fill="${c}"/>`; };
const rnd = seed => () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const wrap = (x, y, s, w, o = {}) => { const sz = o.s || 3, m = w / (sz * (o.k || .5)), L = ['']; s.split(' ').forEach(q => { const c = L[L.length - 1]; if ((c + ' ' + q).length > m && c) L.push(q); else L[L.length - 1] = c ? c + ' ' + q : q; }); return TT(x, y, L, o); };
module.exports = { ...K, h2, h3, P, cell, cols, cap, svg, fig, photo, box, maths, pause, quote, table, sect, top, full, openR, partOpen, n2, pol, arc, path, line, smooth, C, B, arrow, rnd, wrap };
