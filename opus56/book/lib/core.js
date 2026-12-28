// Core helpers: page frame, cosmic folio, stretching type, images, small SVG utilities.
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const TOTAL = 304, AGE = 13787; // pages in the book; age of the universe in millions of years
const MYR = AGE / TOTAL;        // one page = 45.35 million years
const WID = [62, 70, 78, 86, 94, 100, 108, 116, 125];
const credits = JSON.parse(fs.readFileSync(path.join(ROOT, 'images/credits.json'), 'utf8'));
const used = new Map();

const PARTS = [null, 'Measuring time', 'Feeling time', 'Deep time', 'Bending time', 'Now, and the arrow', 'Travelling in time', 'Living with time'];

// ages in millions of years before present; one line per page at most
const EVENTS = [
  [13787, 'Time begins, as far as we can trace it'], [13507, 'Light leaves the earliest galaxy yet confirmed'], [12900, 'Reionisation: light clears the fog'],
  [10000, 'Star formation reaches its peak'], [4567, 'The Solar System forms'], [4500, 'The Moon forms'], [4404, 'Oldest known mineral grain on Earth'],
  [3480, 'Oldest widely accepted fossils'], [2430, 'Oxygen begins to build up in the air'], [1630, 'Early many-celled life with complex cells'], [717, 'The first great global freeze'],
  [539, 'Animals diversify: the Cambrian begins'], [231, 'The first undisputed dinosaurs'], [252, 'The greatest mass extinction'], [66, 'An asteroid ends the age of dinosaurs'],
];
const yr = m => m >= 1000 ? `${(m / 1000).toFixed(2)} billion` : m >= 1 ? `${Math.round(m)} million` : '0';

function riverPath(n) { // continuous across pages; a trickle at the start, wide at the end
  const W = 250, f = X => 3.6 + 1.1 * Math.sin(X / 61) + .7 * Math.sin(X / 23.7 + 1.3), w = X => .18 + 1.55 * Math.pow(X / (W * TOTAL), 1.1);
  const a = [], b = [];
  for (let x = -1; x <= W + 1; x += 3) { const X = (n - 1) * W + x; a.push(`${x.toFixed(1)},${(f(X) - w(X)).toFixed(2)}`); b.unshift(`${x.toFixed(1)},${(f(X) + w(X)).toFixed(2)}`); }
  return { d: 'M' + a.join('L') + 'L' + b.join('L') + 'Z', y: x => f((n - 1) * W + x) };
}
function folio(n) {
  const start = AGE - (n - 1) * MYR, end = start - MYR, r = riverPath(n);
  const e = EVENTS.find(([m]) => m <= start + .001 && m > end);
  let mark = '', lab = '';
  if (e) { const x = (start - e[0]) / MYR * 250, X = Math.max(1.2, Math.min(248.8, x)); mark = `<circle cx="${X}" cy="${r.y(X)}" r="1.5" fill="var(--paper)" stroke="var(--c)" stroke-width=".7"/>`; lab = `<div class="ev" style="${n % 2 ? 'left:19mm' : 'right:19mm'}">${e[1]}</div>`; }
  return `<div class="folio"><svg viewBox="0 0 250 17" preserveAspectRatio="none"><path d="${r.d}" fill="var(--c)"/>${mark}</svg><div class="n">${n}</div><div class="t"><b>${yr(start)}</b> years ago</div>${lab}</div>`;
}
// raised digits are drawn, not typed: the text fonts lack most of them, and a fallback font would show
const SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹', RUN = /[⁻⁺⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, low = r => [...r].map(c => c === '⁻' ? '−' : c === '⁺' ? '+' : SUP.indexOf(c)).join('');
const raise = h => h.replace(/<text([^>]*?font-size="([\d.]+)"[^>]*)>([\s\S]*?)<\/text>/g, (m, a, z, b) => /[⁻⁺⁰¹²³⁴⁵⁶⁷⁸⁹]/.test(b) ? `<text${a}>${b.replace(RUN, r => `<tspan dy="-${(z * .36).toFixed(2)}" font-size="${(z * .68).toFixed(2)}">${low(r)}</tspan><tspan dy="${(z * .36).toFixed(2)}">\u200b</tspan>`)}</text>` : m).replace(RUN, r => `<sup>${low(r)}</sup>`);
function page(n, part, html, o = {}) {
  html = raise(html);
  const side = n % 2 ? 'R' : 'L';
  const tab = part && !o.noTab ? `<div class="tab"><span>${side === 'L' ? 'Part ' + part + ' · ' + PARTS[part] : (o.run || '')}</span></div>` : '';
  return `<section class="page ${side} p${part || 0} ${o.cls || ''}" data-n="${n}" data-title="${o.title || ''}">${html}${tab}${o.noFolio ? '' : folio(n)}</section>`;
}
// letters stretch from width a to width b (Archivo width axis)
function stretch(t, a = 62, b = 125, wt = 800) {
  const L = [...t]; return `<span class="stretch" style="font-weight:${wt}">` + L.map((c, i) => {
    const w = a + (b - a) * (L.length > 1 ? i / (L.length - 1) : 0), k = WID.reduce((p, q) => Math.abs(q - w) < Math.abs(p - w) ? q : p);
    return c === ' ' ? ' ' : `<span style="font-stretch:${k}%">${c}</span>`; }).join('') + '</span>';
}
function img(id, style = '', cls = 'cover') {
  const c = credits[id]; if (!c) throw new Error('no credit entry for image ' + id);
  used.set(id, c); return `<img class="${cls}" src="images/${c.file}" style="${style}" alt="${(c.title || '').replace(/"/g, '')}">`;
}
// one picture across a spread: call with 'L' and 'R'
const half = (id, side, pos = '50%') => `<div class="bleed" style="overflow:hidden">${img(id, `width:200%;max-width:none;height:100%;object-fit:cover;object-position:50% ${pos};position:absolute;top:0;left:${side === 'L' ? 0 : '-100%'}`)}</div>`;
const RAY = `<svg class="ray" viewBox="0 0 200 5" preserveAspectRatio="xMinYMid meet"><circle cx="2" cy="2.5" r="1.7" fill="#d8ab45"/><path d="M2 2.5H196" stroke="#d8ab45" stroke-width=".5"/><path d="M193 .9L196.4 2.5L193 4.1" fill="none" stroke="#d8ab45" stroke-width=".5"/></svg>`;
const eternal = (q, ref, note = '', style = '', cls = '') => `<div class="eternal" style="${style}"><div class="hd">The eternal view</div>${RAY}<div class="q ${cls}">${q}</div><div class="ref">${ref}</div>${note ? `<p class="n">${note}</p>` : ''}</div>`;
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.s || 3}" fill="${o.f || 'var(--ink)'}" font-weight="${o.w || 400}" text-anchor="${o.a || 'start'}" ${o.st ? `style="font-stretch:${o.st}%"` : ''} ${o.x || ''}>${s}</text>`;
const TT = (x, y, lines, o = {}) => lines.map((l, i) => T(x, y + i * (o.lh || (o.s || 3) * 1.28), l, o)).join('');
// chapter scale bar: every duration in the book on one log axis, from the Planck time to the last black hole
function scaleBar(lo, hi, text, style = '') {
  const X = e => 2 + (e + 44) / 152 * 209, m = [[-44, 'Planck time', 'start'], [0, '1 second', 'middle'], [9.4, 'a life', 'start'], [17.64, 'age of the universe', 'start'], [108, 'the last black hole', 'end']];
  let s = `<path d="M${X(-44)} 9H${X(108)}" stroke="var(--ink3)" stroke-width=".35"/>`; for (let e = -40; e <= 100; e += 10) s += `<path d="M${X(e)} 8V10" stroke="var(--ink3)" stroke-width=".3"/>`;
  s += `<rect x="${X(lo)}" y="6.8" width="${Math.max(1.4, X(hi) - X(lo))}" height="4.4" fill="var(--c)"/>`;
  m.forEach(([e, t, a]) => { const up = e === 9.4 || e === 0; s += `<path d="M${X(e)} ${up ? 5 : 11}V${up ? 8 : 13}" stroke="var(--ink)" stroke-width=".3"/>` + T(X(e) + (a === 'start' && e > -44 ? .8 : 0), up ? 4 : 15.6, t, { s: 2.75, a: e === 0 ? 'end' : a, f: 'var(--ink2)' }); });
  return `<div class="scalebar" style="${style}"><svg viewBox="0 0 213 18" style="width:100%;display:block">${s}</svg><div class="cap">${text}</div></div>`;
}
const MARK = { sure: 1, debated: .5, open: 0 };
const dot = (f, st = '') => `<svg class="dot" style="${st}" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4" fill="${f === 1 ? 'var(--ink)' : 'var(--paper)'}" stroke="var(--ink)" stroke-width="1.2"/>${f === .5 ? '<path d="M5 1A4 4 0 0 0 5 9Z" fill="var(--ink)"/>' : ''}</svg>`;
module.exports = { scaleBar, dot, MARK, page, stretch, img, half, eternal, RAY, T, TT, folio, used, credits, TOTAL, AGE, MYR, PARTS, ROOT, EVENTS };
