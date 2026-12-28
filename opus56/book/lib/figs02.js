// Diagrams for chapter 2.
const { T, TT } = require('./core'); const n = v => +v.toFixed(2), D = Math.PI / 180; const { LEN, MON, doy } = require('./figs01');
const A = '#e39b12', K = '#15171d', B = '#7f5200', R = '#c8321e';
// 46 BC: 355 + 23 + 67 = 445 days
function confusion() {
  const k = 206 / 445, seg = [[59, '#f3cf87', ''], [23, R, '23'], [227, '#f3cf87', ''], [67, R, '67'], [69, '#f3cf87', '']]; let x = 0, s = '';
  for (const [d, c, t] of seg) { s += `<rect x="${n(x)}" y="6" width="${n(d * k)}" height="11" fill="${c}"/>`; if (t) s += T(x + d * k / 2, 13.4, '+' + t, { s: 5, w: 800, f: '#fff', a: 'middle' }); x += d * k; }
  s += `<path d="M0 21.5H${n(365.25 * k)}M0 19.8V23.2M${n(365.25 * k)} 19.8V23.2" stroke="${K}" stroke-width=".4" fill="none"/>` + T(365.25 * k / 2, 26.4, 'the length of a real year', { s: 3.2, a: 'middle' }) + T(0, 4, 'January', { s: 3, f: '#4a4f5c' }) + T(206, 4, 'December', { s: 3, f: '#4a4f5c', a: 'end' }) + T((59 + 11.5) * k, 4, 'the usual extra month', { s: 3, a: 'middle', f: R, w: 600 }) + T((59 + 23 + 227 + 33.5) * k, 4, 'two more, before December', { s: 3, a: 'middle', f: R, w: 600 });
  return `<svg viewBox="0 0 206 28">${s}</svg>`;
}
// date of the March equinox in the calendar in force (Meeus polynomials, delta T removed)
function equinox(y) { const a = y >= 1000 ? (Y => 2451623.80984 + 365242.37404 * Y + .05169 * Y * Y - .00411 * Y ** 3 - .00057 * Y ** 4)((y - 2000) / 1000) : (Y => 1721139.29189 + 365242.13740 * Y + .06134 * Y * Y + .00111 * Y ** 3 - .00071 * Y ** 4)(y / 1000); return a - (-20 + 32 * ((y - 1820) / 100) ** 2) / 86400; }
const mar0 = (y, g) => { const Y = y + 4800; return 0 + 365 * Y + Math.floor(Y / 4) + (g ? -Math.floor(Y / 100) + Math.floor(Y / 400) - 32045 : -32083) - .5; }; // JD of 0 March 00:00
function drift() {
  const W = 206, H = 104, X = y => (y + 60) / 2180 * W, Y = d => 5 + (25 - d) * 4.85; let s = `<rect width="${W}" height="${H}" fill="#fdf2dc"/>`;
  for (let d = 8; d <= 24; d += 2) s += `<path d="M0 ${n(Y(d))}H${W}" stroke="#e4d3ab" stroke-width=".2"/>`; for (const d of [8, 12, 16, 20, 24]) s += T(1.4, Y(d) - .7, d + ' March', { s: 2.6, f: '#7d6a3a' });
  s += `<path d="M0 ${n(Y(21))}H${W}" stroke="${B}" stroke-width=".35" stroke-dasharray="1.6 1.1"/>`;
  const line = (a, b, g) => { const p = []; for (let y = a; y <= b; y++) p.push(`${n(X(y))} ${n(Y(equinox(y) - mar0(y, g)))}`); return 'M' + p.join('L'); };
  s += `<path d="${line(-44, 1582, 0)}" fill="none" stroke="${R}" stroke-width=".28"/><path d="${line(1583, 2100, 0)}" fill="none" stroke="${R}" stroke-width=".22" opacity=".45"/><path d="${line(1583, 2100, 1)}" fill="none" stroke="${B}" stroke-width=".32"/>`;
  s += `<path d="M${n(X(1582.7))} ${n(Y(11))}V${n(Y(20))}" stroke="${K}" stroke-width=".9"/><path d="M${n(X(1582.7) - 1.5)} ${n(Y(19.4))}L${n(X(1582.7))} ${n(Y(20.9))}L${n(X(1582.7) + 1.5)} ${n(Y(19.4))}Z" fill="${K}"/>` + T(X(1570), Y(15.6), 'ten days', { s: 3.3, w: 700, a: 'end' }) + T(X(1570), Y(14.8), 'cut out, 1582', { s: 3, a: 'end' });
  s += T(X(470), Y(21.8), 'Caesar’s calendar slips a day in 128 years', { s: 3.2, w: 700, f: R }) + T(X(1600), Y(22.9), 'Pope Gregory’s calendar', { s: 3.2, w: 700, f: B }) + T(X(2100), Y(9.4), 'Caesar’s, if kept', { s: 2.8, f: R, a: 'end' });
  s += `<circle cx="${n(X(325))}" cy="${n(Y(20.5))}" r="1.1" fill="${K}"/>` + T(X(325), Y(17.6), 'AD 325: the Church', { s: 2.8, a: 'middle' }) + T(X(325), Y(16.8), 'settles on 21 March', { s: 2.8, a: 'middle' }) + `<path d="M${n(X(325))} ${n(Y(20.1))}V${n(Y(18.1))}" stroke="${K}" stroke-width=".25"/>`;
  for (const y of [1, 500, 1000, 1500, 2000]) s += `<path d="M${n(X(y))} ${H - 6}V${H - 4.6}" stroke="${B}" stroke-width=".3"/>` + T(X(y), H - 1.4, y === 1 ? 'AD 1' : y, { s: 2.8, a: 'middle', f: '#4a4f5c' });
  return `<svg viewBox="0 0 ${W} ${H}">${s}</svg>`;
}
const october = () => { const d = [1, 2, 3, 4, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]; let s = ''; 'M T W T F S S'.split(' ').forEach((c, i) => s += T(7 + i * 14.6, 5, c, { s: 3.6, w: 700, a: 'middle', f: B })); d.forEach((v, i) => { const x = 7 + (i % 7) * 14.6, y = 18 + Math.floor(i / 7) * 13; s += T(x, y, v, { s: 9.4, w: 800, a: 'middle', st: 86, f: i === 3 || i === 4 ? R : K }); }); s += `<path d="M${7 + 3.5 * 14.6} 9V20" stroke="${R}" stroke-width=".8"/>`; return `<svg viewBox="0 0 102 47">${s}</svg>`; };
// ---- 2027 in twelve calendars ----
const RINGS = [ // name, colour kind, [segments: start day-of-year, label]
  ['sun', [[0, 'Common calendar: 2027']]], ['sun', [[0, 'Japan: the year Reiwa 9']]], ['sun', [[0, 'Thailand: 2570 of the Buddhist era']]],
  ['both', [[0, ''], [doy(1, 6), 'China: from 6 February, the year of the Fire Goat']]], ['sun', [[0, 'Iran: 1405'], [doy(2, 21), '1406 from 21 March']]], ['sun', [[0, 'India: 1948'], [doy(2, 22), '1949 from 22 March']]],
  ['moon', [[0, 'Islamic calendar: 1448'], [doy(5, 6), '1449 from about 6 June']]], ['sun', [[0, 'Coptic Egypt: 1743'], [doy(8, 12), '1744 from 12 Sept']]], ['sun', [[0, 'Ethiopia: 2019'], [doy(8, 12), '2020']]],
  ['both', [[0, 'Jewish calendar: 5787'], [doy(9, 2), '5788']]], ['sun', [[0, 'French Republic: 235'], [doy(8, 23), '236']]]];
const KIND = { sun: [A, '#f0bd5c', K], moon: [K, '#3b4152', '#fff'], both: ['#2f5f93', '#5f8fc4', '#fff'] };
function wheel() {
  const cx = 125, cy = 163, R0 = 106, th = 7.7; let s = '', defs = ''; const P = (r, d) => { const a = d / 365 * 2 * Math.PI; return `${n(cx + r * Math.sin(a))} ${n(cy - r * Math.cos(a))}`; };
  let x = 0; LEN.forEach((l, i) => { const mid = x + l / 2, an = mid / 365 * 360, flip = an > 90 && an < 270, r = R0 + (flip ? 5.6 : 2.6), id = 'm' + i; s += `<path d="M${P(R0 + 1, x)}L${P(R0 + 8, x)}" stroke="${K}" stroke-width=".35"/>`; defs += `<path id="${id}" d="M${flip ? P(r, x + l) : P(r, x)}A${r} ${r} 0 0 ${flip ? 0 : 1} ${flip ? P(r, x) : P(r, x + l)}"/>`; s += `<text font-size="4" font-weight="700" fill="${K}" text-anchor="middle"><textPath href="#${id}" startOffset="50%">${MON[i]}</textPath></text>`; x += l; });
  RINGS.forEach(([k, segs], ri) => { const r1 = R0 - ri * th, r0 = r1 - th + .5, c = KIND[k]; segs.forEach(([a, t], i) => { const b = i + 1 < segs.length ? segs[i + 1][0] : 365, full = b - a >= 365, big = (b - a) / 365 > .5 ? 1 : 0; const e = full ? b - .02 : b;
    s += `<path d="M${P(r1, a)}A${r1} ${r1} 0 ${big} 1 ${P(r1, e)}L${P(r0, e)}A${r0} ${r0} 0 ${big} 0 ${P(r0, a)}Z" fill="${c[segs.length > 1 && i ? 1 : 0]}"/>`;
    if (!t) return; const fs = ri < 3 ? 4.3 : ri < 7 ? 4 : ri < 9 ? 3.5 : 3; const pad = fs * .62 / (2 * Math.PI * r1) * 365; const long = segs.length === 1, st = long ? 4 : a + pad, en = long ? 361 : b - pad, r = (r0 + r1) / 2 - fs * .35; const id = `r${ri}_${i}`, bg = (en - st) / 365 > .5 ? 1 : 0; defs += `<path id="${id}" d="M${P(r, st)}A${n(r)} ${n(r)} 0 ${bg} 1 ${P(r, en)}"/>`; s += `<text font-size="${fs}" font-weight="600" fill="${segs.length > 1 && i && k === 'sun' ? K : c[2]}"><textPath href="#${id}">${t}</textPath></text>`; if (i) s += `<path d="M${P(r1 + .2, a)}L${P(r0 - .2, a)}" stroke="#fff" stroke-width=".9"/>`; }); });
  s += `<circle cx="${cx}" cy="${cy}" r="${n(R0 - 11 * th - .6)}" fill="#f3f4f7"/>` + TT(cx, cy - 7.5, ['Maya', 'Long Count'], { s: 3.6, w: 700, a: 'middle', lh: 4.4 }) + TT(cx, cy + 2.6, ['13.0.14.4.4', 'on 1 January,', '13.0.15.4.8', 'on 31 December'], { s: 2.9, a: 'middle', lh: 3.9 });
  s += `<path d="M${cx} ${cy - R0 - 9}V${n(cy - R0 + 11 * th)}" stroke="${K}" stroke-width=".5"/>`;
  return `<svg viewBox="0 0 250 300" class="abs" style="left:0;top:0;width:250mm;height:300mm" data-ok><defs>${defs}</defs>${s}</svg>`;
}
const strat = k => { const sun = (x, o = 1) => `<g opacity="${o}"><circle cx="${x}" cy="16" r="6.4" fill="${A}"/>${Array.from({ length: 12 }, (_, i) => { const a = i * 30 * D; return `<path d="M${n(x + 8 * Math.cos(a))} ${n(16 + 8 * Math.sin(a))}L${n(x + 10.6 * Math.cos(a))} ${n(16 + 10.6 * Math.sin(a))}" stroke="${A}" stroke-width="1.1"/>`; }).join('')}</g>`, moon = (x, o = 1) => `<path opacity="${o}" d="M${x + 2} 7.6A8.4 8.4 0 1 0 ${x + 2} 24.4A10.6 10.6 0 0 1 ${x + 2} 7.6Z" fill="${K}"/>`, x = (c) => `<path d="M${c - 10} 6L${c + 10} 26" stroke="${R}" stroke-width="1.2"/>`; return `<svg viewBox="0 0 48 32">${k === 'sun' ? sun(13) + moon(37, .18) + x(35) : k === 'moon' ? sun(13, .22) + x(13) + moon(37) : k === 'both' ? sun(13) + moon(37) : sun(13, .22) + x(13) + moon(37, .18) + x(35)}</svg>`; };
// ---- ten-hour dial of the French Revolution ----
function decimal() {
  const c = 80, R1 = 74; let s = `<circle cx="${c}" cy="${c}" r="79" fill="#7f5200"/><circle cx="${c}" cy="${c}" r="77" fill="#fbf6ea"/>`; const p = (r, f) => [n(c + r * Math.sin(f * 2 * Math.PI)), n(c - r * Math.cos(f * 2 * Math.PI))];
  for (let i = 0; i < 100; i++) { const a = p(R1, i / 100), b = p(R1 - (i % 10 ? i % 5 ? 2.6 : 3.8 : 5.4), i / 100); s += `<path d="M${a}L${b}" stroke="${K}" stroke-width="${i % 10 ? .4 : 1.1}"/>`; }
  for (let i = 1; i <= 10; i++) { const q = p(61, i / 10); s += T(q[0], q[1] + 4.7, i, { s: 13, w: 800, a: 'middle', st: 86 }); }
  s += `<circle cx="${c}" cy="${c}" r="47" fill="none" stroke="#c9b27a" stroke-width=".4"/><circle cx="${c}" cy="${c}" r="37.5" fill="none" stroke="#c9b27a" stroke-width=".4"/>`; for (let i = 0; i < 24; i++) { const q = p(42.2, i / 24), a = p(47, i / 24), b = p(45.6, i / 24); s += `<path d="M${a}L${b}" stroke="#8a7440" stroke-width=".4"/>` + T(q[0], q[1] + 1.25, i || 24, { s: 3.7, w: 600, a: 'middle', f: '#7f5200' }); }
  const hand = (f, l, w, col) => `<g transform="rotate(${f * 360} ${c} ${c})"><path d="M${c - w} ${c + 9}L${c - w * .5} ${c - l + 6}L${c} ${c - l}L${c + w * .5} ${c - l + 6}L${c + w} ${c + 9}Z" fill="${col}"/></g>`;
  s += hand(.635, 52, 2.2, R) + hand(.35, 70, 1.5, K) + `<circle cx="${c}" cy="${c}" r="3.6" fill="${K}"/><circle cx="${c}" cy="${c}" r="1.2" fill="#fbf6ea"/>`;
  return `<svg viewBox="0 0 160 160">${s}</svg>`;
}
const FR = [['Vendémiaire', 'grape harvest', '#9c4a6b'], ['Brumaire', 'mist', '#8f8f9c'], ['Frimaire', 'frost', '#7d93ab'], ['Nivôse', 'snow', '#a9bfd1'], ['Pluviôse', 'rain', '#7fa3bd'], ['Ventôse', 'wind', '#93b3a7'], ['Germinal', 'budding', '#8fb06a'], ['Floréal', 'blossom', '#d9a0b5'], ['Prairial', 'meadows', '#74a051'], ['Messidor', 'grain harvest', '#e0b03f'], ['Thermidor', 'heat', '#df8a35'], ['Fructidor', 'fruit', '#c8582f']];
// ---- five groups, five-day week ----
function soviet() {
  const G = [['#e39b12', 'You'], ['#c8321e', 'Your husband'], ['#5f8fc4', 'Your mother'], ['#3f8250', 'Your best friend'], ['#6b3fd1', 'Your neighbour']]; let s = ''; const X = d => 34 + d * 5.75; for (let d = 0; d < 30; d++) s += T(X(d) + 2.4, 4, d + 1, { s: 2.6, a: 'middle', f: '#4a4f5c' });
  G.forEach(([c, t], g) => { const y = 7 + g * 7; s += T(0, y + 3.9, t, { s: 3.2, w: g ? 400 : 700 }); for (let d = 0; d < 30; d++) s += `<rect x="${n(X(d))}" y="${y}" width="5.1" height="5.8" fill="${d % 5 === g ? c : '#eceef2'}"/>`; });
  return `<svg viewBox="0 0 206 42">${s}</svg>`;
}
module.exports = { confusion, drift, october, wheel, strat, decimal, FR, soviet, equinox, mar0 };
