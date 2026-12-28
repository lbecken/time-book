const { T, TT } = require('./core'); const O = require('./orloj');
const n = v => +v.toFixed(2);
// ---- verge step sequence, unrolled. Plan geometry: rim of the wheel lies 4 units behind the verge, pallets are 9 long and
// 100 degrees apart. A tooth meets a pallet at 35 degrees and slips off its tip at 63.6; pitch follows from that.
function vergeStep(k) {
  const D = Math.PI / 180, LEN = 9, d = 4, vx = 23, th = [-15, 0, 15, 26][k - 1], au = th + 50, al = th - 50;
  const cx = a => d * Math.tan(a * D), rel = Math.sqrt(LEN * LEN - d * d), drop = 1, half = rel - cx(35) + drop, P = 2 * half, s0 = [0, cx(50) - cx(35), half, half - (cx(35) - cx(24))][k - 1];
  const U = vx + cx(35) + s0, B = vx - cx(35) + half - s0, wT = P * .84, uy = 37, ly = 64, cid = 'vs' + k; // leading faces of the teeth
  const teeth = (y, f, dir) => { let t = ''; for (let i = -4; i < 5; i++) { const x = f + i * P; t += dir > 0 ? `M${n(x - wT)} ${y}L${n(x)} ${y - 8}V${y}Z` : `M${n(x + wT)} ${y}L${n(x)} ${y - 8}V${y}Z`; } return t; };
  const pu = LEN * Math.sin(au * D), pl = LEN * Math.sin(al * D), fl = (a, c) => `<path d="M23 13L${n(23 + 5.6 * Math.sin(a * D))} ${n(13 - 5.6 * Math.cos(a * D))}" stroke="${c}" stroke-width="1.5"/>`;
  return `<svg viewBox="0 0 46 75"><defs><clipPath id="${cid}"><rect x="0" y="0" width="46" height="75"/></clipPath></defs><g clip-path="url(#${cid})">
  <circle cx="23" cy="13" r="11.8" fill="#fff"/>${fl(au, '#c8321e')}${fl(al, '#e88a7c')}<g transform="rotate(${th * 1.5} 23 13)"><rect x="12.4" y="12.1" width="21.2" height="1.8" fill="#3a3d46"/><circle cx="14.4" cy="13" r="1.9" fill="#8b909d"/><circle cx="31.6" cy="13" r="1.9" fill="#8b909d"/></g><circle cx="23" cy="13" r="1.4" fill="#c8321e"/>
  <path d="${teeth(uy, U, 1)}" fill="#dc9a1c"/><rect x="0" y="${uy}" width="46" height="2.2" fill="#dc9a1c"/><path d="${teeth(ly, B, -1)}" fill="#dc9a1c"/><rect x="0" y="${ly}" width="46" height="2.2" fill="#dc9a1c"/>
  <rect x="22.2" y="26" width="1.6" height="42" fill="#c8321e"/><rect x="23" y="29.4" width="${n(pu)}" height="5.4" fill="#c8321e" opacity=".86"/><rect x="${n(23 + pl)}" y="56.4" width="${n(-pl)}" height="5.4" fill="#e88a7c" opacity=".9"/>
  <path d="M${k === 4 ? '42 43h-6m2 -1.4l-2 1.4l2 1.4' : '36 43h6m-2 -1.4l2 1.4l-2 1.4'}" stroke="#7f5200" stroke-width=".8" fill="none"/><path d="M${k === 4 ? '4 70.4h6m-2 -1.4l2 1.4l-2 1.4' : '10 70.4h-6m2 -1.4l-2 1.4l2 1.4'}" stroke="#7f5200" stroke-width=".8" fill="none"/></g></svg>`;
}
// ---- Prague dial for a given solar longitude and hour angle ----
function dial({ lon, ha }) {
  const S = 50, cx = 106.5, cy = 102, R = O.R * S, P = (x, y) => `${n(cx + x * S)} ${n(cy + y * S)}`, { ra, dec } = O.eq(lon), lst = ra + ha, D = O.D;
  const circ = (c, extra) => `<circle cx="${n(cx + (c.cx || 0) * S)}" cy="${n(cy + (c.cy || 0) * S)}" r="${n(c.r * S)}" ${extra}/>`;
  let s = `<defs><clipPath id="dd"><circle cx="${cx}" cy="${cy}" r="${R}"/></clipPath></defs>`;
  s += `<circle cx="${cx}" cy="${cy}" r="${R + 19}" fill="#1b1d24"/><circle cx="${cx}" cy="${cy}" r="${R + 11.2}" fill="#23262f" stroke="#cf9f3c" stroke-width=".5"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="#4d8fc4"/>`;
  s += `<g clip-path="url(#dd)">${circ(O.alt(0), 'fill="#d9773a"')}${circ(O.alt(-18), 'fill="#14161d"')}`;
  // unequal hours
  for (let k = 1; k < 12; k++) { const p = []; for (let d = -23.44; d <= 23.45; d += 2.93) { const H0 = Math.acos(-Math.tan(50.087 * D) * Math.tan(d * D)) / D, H = (-H0 + k * 2 * H0 / 12) * D; p.push(P(O.r(d) * Math.sin(H), -O.r(d) * Math.cos(H))); } s += `<path d="M${p.join('L')}" fill="none" stroke="#f3cf73" stroke-width="${k === 6 ? .5 : .3}"/>`; }
  s += circ({ r: 1 }, 'fill="none" stroke="#f3cf73" stroke-width=".35"') + circ({ r: O.r(-23.44) }, 'fill="none" stroke="#f3cf73" stroke-width=".35"') + '</g>';
  // hour ring, twice twelve
  const rom = ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
  for (let h = 0; h < 24; h++) { const a = (h * 15) * D, rr = R + 5.6; s += `<text x="${n(cx + rr * Math.sin(a))}" y="${n(cy - rr * Math.cos(a))}" font-size="5" font-weight="700" fill="#f0c65f" text-anchor="middle" dominant-baseline="central" transform="rotate(${h * 15} ${n(cx + rr * Math.sin(a))} ${n(cy - rr * Math.cos(a))})">${rom[h % 12]}</text>`; }
  // old Czech hours, 24 at sunset
  const H0 = Math.acos(-Math.tan(50.087 * D) * Math.tan(dec * D)) / D; for (let h = 1; h <= 24; h++) { const a = H0 + h * 15, x = cx + (R + 15) * Math.sin(a * D), y = cy - (R + 15) * Math.cos(a * D); s += `<text x="${n(x)}" y="${n(y)}" font-size="4.2" font-weight="${h === 24 ? 800 : 500}" fill="${h === 24 ? '#fff' : '#b9bdc9'}" text-anchor="middle" dominant-baseline="central" transform="rotate(${n(a)} ${n(x)} ${n(y)})">${h}</text>`; }
  // zodiac ring
  const e = O.ecl(lst), rin = e.r - .2; s += `<circle cx="${n(cx + e.cx * S)}" cy="${n(cy + e.cy * S)}" r="${n((e.r - .09) * S)}" fill="none" stroke="#17191f" stroke-width="${.18 * S}" opacity=".93"/>` + circ(e, 'fill="none" stroke="#f0c65f" stroke-width=".5"') + circ({ ...e, r: e.r - .18 }, 'fill="none" stroke="#f0c65f" stroke-width=".4"');
  const Z = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'], C0 = { x: e.cx, y: e.cy };
  const onE = l => { const q = O.eq(l); return O.pt(q.ra, q.dec, lst); };
  for (let i = 0; i < 12; i++) { const p = onE(i * 30), dx = p.x - C0.x, dy = p.y - C0.y, L = Math.hypot(dx, dy); s += `<path d="M${P(p.x, p.y)}L${P(C0.x + dx / L * (L - .18), C0.y + dy / L * (L - .18))}" stroke="#f0c65f" stroke-width=".4"/>`;
    const m = onE(i * 30 + 15), mx = m.x - C0.x, my = m.y - C0.y, M = Math.hypot(mx, my), X = cx + (C0.x + mx / M * (M - .09)) * S, Y = cy + (C0.y + my / M * (M - .09)) * S; let an = Math.atan2(my, mx) / D + 90; if (Math.cos(an * D) < 0) an += 180; const arc = Math.hypot(onE(i * 30 + 28).x - onE(i * 30 + 2).x, onE(i * 30 + 28).y - onE(i * 30 + 2).y) * S; if (Math.abs(((i * 30 + 15 - lon + 540) % 360) - 180) > 10) s += `<text x="${n(X)}" y="${n(Y)}" font-size="${Math.min(4, arc / Z[i].length * 1.75).toFixed(2)}" font-weight="600" fill="#f7e3ac" text-anchor="middle" dominant-baseline="central" transform="rotate(${n(an)} ${n(X)} ${n(Y)})">${Z[i]}</text>`; }
  // hand + sun
  const a = ha * D, sun = O.pt(ra, dec, lst), hx = cx + (R + 9) * Math.sin(a), hy = cy - (R + 9) * Math.cos(a); s += `<path d="M${cx - 14 * Math.sin(a)} ${cy + 14 * Math.cos(a)}L${n(hx)} ${n(hy)}" stroke="#f6c945" stroke-width="1.5"/><circle cx="${n(hx)}" cy="${n(hy)}" r="2.6" fill="#f6c945"/><circle cx="${cx}" cy="${cy}" r="3.2" fill="#f6c945"/>`;
  s += `<circle cx="${n(cx + sun.x * S)}" cy="${n(cy + sun.y * S)}" r="4.6" fill="#ffd84d" stroke="#7a4e00" stroke-width=".5"/>` + Array.from({ length: 16 }, (_, i) => { const t = i * 22.5 * D, x = cx + sun.x * S, y = cy + sun.y * S; return `<path d="M${n(x + 5.2 * Math.cos(t))} ${n(y + 5.2 * Math.sin(t))}L${n(x + 7.2 * Math.cos(t))} ${n(y + 7.2 * Math.sin(t))}" stroke="#ffd84d" stroke-width=".8"/>`; }).join('');
  const num = (x, y, k) => `<circle cx="${n(x)}" cy="${n(y)}" r="3.7" fill="#fff" stroke="#15171d" stroke-width=".5"/><text x="${n(x)}" y="${n(y + .1)}" font-size="4.6" font-weight="800" fill="#15171d" text-anchor="middle" dominant-baseline="central">${k}</text>`;
  const at = (rr, deg) => [cx + rr * Math.sin(deg * D), cy - rr * Math.cos(deg * D)];
  s += num(...at(R + 5.6, ha + 7.5), 1) + num(cx + sun.x * S - 8.5, cy + sun.y * S - 4.5, 2) + num(...at(R * .8, 298), 3) + num(...at(R * .93, 244), 4) + num(...at(R * .62, 187), 5) + num(...at(R * .47, 331), 6) + num(...at(R + 15, H0 + 7.5), 7);
  return `<svg viewBox="0 0 213 204" data-ok>${s}</svg>`;
}
// ---- pendulums to scale 1:20 ----
function pendulums() {
  const items = [[6.21, '0.5 s', '6 cm', 14], [24.8, '1 second', '25 cm', 32], [99.4, '2 seconds', '99 cm', 60], [396.2, '4 seconds', '3.96 m', 108]], y0 = 8; let s = `<path d="M2 ${y0}H140" stroke="#15171d" stroke-width="1.4"/>`;
  items.forEach(([L, t, l, x]) => { const len = L / 2, a = 9 * Math.PI / 180, bx = x + len * Math.sin(a), by = y0 + len * Math.cos(a), r = L < 20 ? 1.6 : L < 50 ? 2.3 : L < 150 ? 3.6 : 6.5;
    s += `<path d="M${n(x - len * Math.sin(a))} ${n(by)}A${len} ${len} 0 0 0 ${n(bx)} ${n(by)}" fill="none" stroke="#e39b12" stroke-width=".5" stroke-dasharray="1.4 1.2"/><path d="M${x} ${y0}V${y0 + len}" stroke="#c9ccd4" stroke-width=".4"/><path d="M${x} ${y0}L${n(bx)} ${n(by)}" stroke="#15171d" stroke-width=".5"/><circle cx="${n(bx)}" cy="${n(by)}" r="${r}" fill="#e39b12"/>`;
    const ly = y0 + len + r + 5; s += T(x - (L > 300 ? 0 : 4), n(ly + (L < 20 ? 1 : 0)), t, { s: 3.5, w: 800, a: 'middle' }) + T(x - (L > 300 ? 0 : 4), n(ly + 4.4 + (L < 20 ? 1 : 0)), l, { s: 3, f: '#4a4f5c', a: 'middle' }); });
  return `<svg viewBox="0 0 142 226" style="overflow:visible">${s}</svg>`;
}
// ---- globe with 15-degree hours and the Deptford's route ----
function globe() {
  const g = require('d3-geo'), topo = require('topojson-client'), w = require('./land-50m.json');
  const pr = g.geoOrthographic().rotate([40, -30]).scale(98).translate([106.5, 104]).clipAngle(90).precision(.2), P = g.geoPath(pr).digits(2), land = topo.feature(w, w.objects.land); let s = `<circle cx="106.5" cy="104" r="98" fill="#dcebf3"/>`;
  for (let k = -7; k < 2; k++) { if (k % 2) continue; const lon = k * 15, pts = []; for (let la = -90; la <= 90; la += 3) pts.push([lon - 7.5, la]); for (let la = 90; la >= -90; la -= 3) pts.push([lon + 7.5, la]); }
  s += `<path d="${P(land)}" fill="#e9d9b4" stroke="#b7995a" stroke-width=".25"/>`;
  for (let lon = -120; lon <= 45; lon += 15) s += `<path d="${P({ type: 'LineString', coordinates: Array.from({ length: 57 }, (_, i) => [lon, -84 + i * 3]) })}" fill="none" stroke="${lon === 0 ? '#15171d' : '#6d7a86'}" stroke-width="${lon === 0 ? 1 : .35}"/>`;
  for (let la = -30; la <= 60; la += 30) s += `<path d="${P({ type: 'LineString', coordinates: Array.from({ length: 121 }, (_, i) => [-180 + i * 3, la]) })}" fill="none" stroke="#6d7a86" stroke-width=".25" stroke-dasharray="1 1"/>`;
  const route = [[-1.1, 50.75], [-5.8, 49.3], [-10.5, 44], [-14.8, 37], [-16.9, 32.65], [-21, 27.5], [-32, 21], [-46, 17], [-58, 15.8], [-66, 16], [-76.8, 17.9]]; const sm = []; for (let i = 0; i < route.length - 1; i++) { const p = [route[Math.max(0, i - 1)], route[i], route[i + 1], route[Math.min(route.length - 1, i + 2)]]; for (let t = 0; t < 1; t += .1) sm.push([0, 1].map(k => .5 * (2 * p[1][k] + (p[2][k] - p[0][k]) * t + (2 * p[0][k] - 5 * p[1][k] + 4 * p[2][k] - p[3][k]) * t * t + (3 * p[1][k] - p[0][k] - 3 * p[2][k] + p[3][k]) * t * t * t))); } sm.push(route.at(-1)); s += `<path d="${P({ type: 'LineString', coordinates: sm })}" fill="none" stroke="#c8321e" stroke-width="1.4" stroke-linejoin="round"/>`;
  for (let k = 0; k <= 6; k++) { const [x, y] = pr([-15 * k, 3]); s += `<circle cx="${n(x)}" cy="${n(y)}" r="7.6" fill="#fff" stroke="#15171d" stroke-width=".4"/>`; const h = 12 - k, a = h * 30 * O.D; s += `<path d="M${n(x)} ${n(y)}L${n(x + 3.8 * Math.sin(a))} ${n(y - 3.8 * Math.cos(a))}" stroke="#15171d" stroke-width="1.1" stroke-linecap="round"/><path d="M${n(x)} ${n(y)}V${n(y - 6)}" stroke="#15171d" stroke-width=".7" stroke-linecap="round"/>` + T(n(x), n(y + 12.6), k ? `${h} am` : 'noon', { s: 3.4, w: 700, a: 'middle', x: 'paint-order="stroke" stroke="#fff" stroke-width="1.2"' }) + T(n(x), n(y + 16.4), k ? `${15 * k}° W` : '0°', { s: 2.8, f: '#4a4f5c', a: 'middle' }); }
  const lab = (c, t, dx, dy, a = 'start') => { const [x, y] = pr(c); return `<circle cx="${n(x)}" cy="${n(y)}" r="1.7" fill="#c8321e" stroke="#fff" stroke-width=".5"/>` + T(n(x + dx), n(y + dy), t, { s: 3.7, w: 700, a, x: 'paint-order="stroke" stroke="#fff" stroke-width="1.1" stroke-linejoin="round"' }); };
  s += lab([-1.1, 50.75], 'Portsmouth', 3, -1.5) + lab([-16.9, 32.65], 'Madeira', 3, 1.4) + lab([-76.8, 17.9], 'Jamaica', -2, -4, 'end');
  return `<svg viewBox="0 0 213 208" data-ok>${s}<circle cx="106.5" cy="104" r="98" fill="none" stroke="#8fa9b8" stroke-width=".5"/></svg>`;
}
// ---- H4's loss ----
function rate() {
  const X = d => 14 + d * .86, Y = s => 6 + s * .2; let s = ''; for (const v of [0, 60, 120, 180]) s += `<path d="M14 ${Y(v)}H86" stroke="#c9ccd4" stroke-width=".25"/>` + T(12, Y(v) + 1, v ? v / 60 + ' min' : '0', { s: 2.9, a: 'end', f: '#4a4f5c' });
  s += `<path d="M${X(0)} ${Y(0)}L${X(81.2)} ${Y(216.5)}" stroke="#e39b12" stroke-width="1.6"/><path d="M${X(0)} ${Y(0)}H${X(81.2)}" stroke="#15171d" stroke-width=".5" stroke-dasharray="1.3 1.1"/>`;
  s += T(X(33), Y(56), 'the steady loss', { s: 3.1, w: 600, f: '#7f5200' }) + T(X(33), Y(56) + 4, 'Harrison declared', { s: 3.1, w: 600, f: '#7f5200' }) + T(X(0), Y(236) + 2, 'day 0', { s: 2.9, f: '#4a4f5c' }) + T(X(81), Y(236) + 2, 'day 81', { s: 2.9, f: '#4a4f5c', a: 'end' });
  s += `<circle cx="${X(81.2)}" cy="${Y(219)}" r="1.5" fill="#c8321e"/>` + T(X(68), Y(226), '5 s unexplained', { s: 3.1, w: 700, f: '#c8321e', a: 'end' });
  return `<svg viewBox="0 0 90 57">${s}</svg>`;
}
// ---- seven centuries of error; side L or R of one drawing 500 wide ----
const CL = [[1350, 900, 'Verge-and-foliot tower clock', '15 min a day, roughly', 1], [1657, 60, 'Huygens’s pendulum', 'under a minute'], [1675, 600, 'Watch with balance spring', '10 minutes', 1], [1721, 1, 'Graham’s compensated pendulum', '1 second'], [1764, .83, 'Harrison’s H4', 'at sea: 0.06 to 0.8 s'], [1889, .01, 'Riefler regulator', '1/100 second'], [1921, .003, 'Shortt free pendulum', '1 second a year'], [1955, 9e-6, 'First caesium clock', '1 second in 300 years'], [1969, .2, 'Quartz wristwatch', '0.2 s'], [2002, 8e-11, 'Caesium fountain NIST-F1', '1 s in 30 million years'], [2024, 7e-14, 'Strontium lattice', ''], [2026, 1e-14, 'Lutetium ion, Singapore', '1 s in 260 billion years']];
function ladder(side) {
  const X = y => y < 1900 ? 22 + (y - 1300) / 600 * 216 : 266 + (y - 1900) / 130 * 172, Y = v => 10 + (3.3 - Math.log10(v)) * 8.1, dx = side === 'R' ? 250 : 0, H = 164; let s = '';
  const G = [[600, '10 minutes a day'], [60, '1 minute a day'], [1, '1 second a day'], [1 / 365.25, '1 second a year'], [1 / 365250, '1 second in a thousand years'], [1 / 3.6525e8, '1 second in a million years'], [2e-13, '1 second in the age of the universe']];
  G.forEach(([v, t]) => { s += `<path d="M0 ${n(Y(v))}H500" stroke="#c9ccd4" stroke-width=".25"/>`; if (side === 'R') s += T(485, n(Y(v) - 1.4), t, { s: 2.9, f: '#4a4f5c', a: 'end' }); else if (v < 1) s += ''; });
  const best = CL.filter(c => ![1675, 1969].includes(c[0])); const pts = best.map(c => [X(c[0]), Y(c[1])]); let d = `M0 ${n(pts[0][1])}L`; const mid = []; pts.forEach(([x, y], i) => { if (i) mid.push(`${n(x)} ${n(pts[i - 1][1])}`); mid.push(`${n(x)} ${n(y)}`); }); d += mid.join('L') + `L500 ${n(pts.at(-1)[1])}V${H + 4}H0Z`;
  s = `<path d="${d}" fill="#fdf2dc"/><path d="${d.replace(/V[\d.]+H0Z$/, '')}" fill="none" stroke="#e39b12" stroke-width="1.6" stroke-linejoin="round"/>` + s;
  const pos = { 1350: [0, -7.6], 1657: [-2, 7, 'end'], 1675: [3.5, -4.4], 1721: [-2, 7, 'end'], 1764: [2, -7.6], 1889: [-3, 7, 'end'], 1921: [2, -7.6], 1955: [-3, 7, 'end'], 1969: [4, -.5], 2002: [-3, 7, 'end'], 2024: [-4, 1, 'end'], 2026: [-4, 7, 'end'] };
  CL.forEach(([y, v, t, e, h]) => { const x = X(y), yy = Y(v), [px, py, a] = pos[y]; s += `<circle cx="${n(x)}" cy="${n(yy)}" r="2" fill="${h || y === 1969 ? '#fff' : '#15171d'}" stroke="#15171d" stroke-width=".8"/>`; if (y === 1764) s += `<path d="M${n(x)} ${n(Y(.83))}V${n(Y(.06))}" stroke="#15171d" stroke-width=".8"/><circle cx="${n(x)}" cy="${n(Y(.06))}" r="2" fill="#15171d"/>`;
    s += T(n(x + px), n(yy + py), `${y}  ${t}`, { s: 3.35, w: 700, a: a || 'start', x: `paint-order="stroke" stroke="${a ? '#fdf2dc' : '#fff'}" stroke-width="1.3"` }) + (e ? T(n(x + px), n(yy + py + 4), e, { s: 2.95, f: '#4a4f5c', a: a || 'start', x: `paint-order="stroke" stroke="${a ? '#fdf2dc' : '#fff'}" stroke-width="1.3"` }) : ''); });
  for (const y of [1300, 1400, 1500, 1600, 1700, 1800]) s += T(X(y), H + 1, y, { s: 3, w: 600, f: '#7d8290', a: 'middle' }); for (const y of [1900, 1920, 1940, 1960, 1980, 2000, 2020]) s += T(X(y), H + 1, y, { s: 3, w: 600, f: '#7d8290', a: 'middle' });
  return `<svg class="abs" style="left:0;width:250mm;height:168mm;top:56mm" viewBox="${dx} 0 250 168" data-ok>${s}</svg>`;
}
module.exports = { vergeStep, dial, pendulums, globe, rate, ladder };
