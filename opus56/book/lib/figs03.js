// Diagrams for chapter 3.
const { T, TT } = require('./core'); const n = v => +v.toFixed(2), D = Math.PI / 180; const A = '#e39b12', K = '#15171d', B = '#7f5200', R = '#c8321e', W = '#7fb0d6', W2 = '#4d86b5';
const ROM = { 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI', 12: 'XII', 13: 'I', 14: 'II', 15: 'III', 16: 'IV', 17: 'V', 18: 'VI', 19: 'VII' };
// why a leaning stick works: its line is parallel to the Earth's axis everywhere
function earthDial() {
  const cx = 46, cy = 52, r = 33, tilt = 23.4; let s = `<rect width="104" height="100" fill="#fdf2dc"/>`; const ax = a => [Math.sin(a * D), -Math.cos(a * D)], u = ax(tilt); // axis direction
  s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#5f8fc4"/><path d="M${n(cx - u[0] * (r + 13))} ${n(cy - u[1] * (r + 13))}L${n(cx + u[0] * (r + 13))} ${n(cy + u[1] * (r + 13))}" stroke="${K}" stroke-width=".6" stroke-dasharray="2 1.3"/>`;
  s += `<ellipse cx="${cx}" cy="${cy}" rx="${r}" ry="6" transform="rotate(${tilt} ${cx} ${cy})" fill="none" stroke="#fff" stroke-width=".4" opacity=".8"/>`;
  for (const lat of [51.5, 10]) { const g = tilt + 90 - lat, z = [Math.sin(g * D), -Math.cos(g * D)], p = [cx + z[0] * r, cy + z[1] * r], t = [Math.cos(g * D), Math.sin(g * D)]; // tangent plane
    s += `<path d="M${n(p[0] - t[0] * 10)} ${n(p[1] - t[1] * 10)}L${n(p[0] + t[0] * 10)} ${n(p[1] + t[1] * 10)}" stroke="${B}" stroke-width="1.5"/>`; const q = [p[0] + t[0] * 7, p[1] + t[1] * 7]; const L = lat > 40 ? 17 : 21; s += `<path d="M${n(q[0])} ${n(q[1])}L${n(q[0] + u[0] * L)} ${n(q[1] + u[1] * L)}" stroke="${R}" stroke-width="1.3" stroke-linecap="round"/>`; }
  s += T(cx + u[0] * (r + 13) + 1, cy + u[1] * (r + 13) + 1, 'the Earth’s axis', { s: 3 }) + T(72, 24, 'London', { s: 3.2, w: 700 }) + T(83, 45, 'Addis Ababa', { s: 3.2, w: 700, a: 'start' });
  return `<svg viewBox="0 0 104 100">${s}</svg>`;
}
const ang = (lat, h) => { const H = (h - 12) * 15; return Math.atan2(Math.sin(lat * D) * Math.sin(H * D), Math.cos(H * D)) / D; };
// a dial face and its gnomon, ready to copy
function dialFace(lat) {
  const cx = 76, cy = 88, r = 66; let s = `<rect x=".3" y=".3" width="152" height="103.4" fill="#fbf6ea" stroke="${B}" stroke-width=".6"/>`;
  s += `<path d="M${cx - r - 5} ${cy}A${r + 5} ${r + 5} 0 0 1 ${cx + r + 5} ${cy}" fill="none" stroke="${B}" stroke-width=".4"/><path d="M${cx - r + 6} ${cy}A${r - 6} ${r - 6} 0 0 1 ${cx + r - 6} ${cy}" fill="none" stroke="${B}" stroke-width=".4"/>`;
  for (let h = 6; h <= 18; h += .25) { const a = ang(lat, h), full = h % 1 === 0, half = h % .5 === 0; const p = q => [n(cx + q * Math.sin(a * D)), n(cy - q * Math.cos(a * D))]; if (p(r)[1] > 102 || h < 5 || h > 19) continue; if (full) { s += `<path d="M${cx} ${cy}L${p(r - 6)}" stroke="${K}" stroke-width="${h === 12 ? .7 : .4}"/>`; const q = p(r - .6); s += `<text transform="translate(${q}) rotate(${n(a)})" y="1.9" text-anchor="middle" font-size="5.4" font-weight="700" font-family="Archivo">${ROM[h]}</text>`; } else s += `<path d="M${p(r - 6)}L${p(r - (half ? 9.5 : 8))}" stroke="${K}" stroke-width=".25"/>`; }
  s += `<path d="M${cx} ${cy}V${cy - 48}" stroke="${R}" stroke-width="1.6"/>` + T(cx + 2.2, cy - 41, 'stand the triangle here', { s: 2.9, f: R, w: 600 }) + T(cx, 9.6, 'north', { s: 3.2, a: 'middle', f: B, w: 700 });
  const gx = 160, gy = 84, L = 48; s += `<path d="M${gx} ${gy}H${gx + L}V${n(gy - L * Math.tan(lat * D))}Z" fill="${R}"/><path d="M${gx + 12} ${gy}A12 12 0 0 0 ${n(gx + 12 * Math.cos(lat * D))} ${n(gy - 12 * Math.sin(lat * D))}" fill="none" stroke="#fff" stroke-width=".5"/>` + T(gx + 13.6, gy - 3, lat + '°', { s: 4.4, w: 800, f: '#fff' }) + TT(gx, gy + 5.4, ['The triangle. Its angle is', 'your latitude. Its long side', 'throws the shadow.'], { s: 3, lh: 4.1 });
  return `<svg viewBox="0 0 214 104">${s}</svg>`;
}
// the vessel from Karnak in section (34.5 cm high, 46 cm and 26 cm across outside) with the ideal profile r ~ h^(1/4)
function karnak() {
  const cx = 46, k = 1.62, H = 34.5, by = 80, r = h => 13 + 10 * h / H, X = (h, s, f) => cx + s * f(h) * k, Y = h => by - h * k; let s = '';
  const prof = (f, a, b) => { const p = []; for (let i = 0; i <= 30; i++) { const h = a + (b - a) * i / 30; p.push([h, f(h)]); } return p; };
  s += `<path d="M${n(X(H, -1, r) - 2.4)} ${n(Y(H))}L${n(X(0, -1, r) - 2.4)} ${by + 3}H${n(X(0, 1, r) + 2.4)}L${n(X(H, 1, r) + 2.4)} ${n(Y(H))}H${n(X(H, 1, r))}L${n(X(0, 1, r))} ${by}H${n(X(0, -1, r))}L${n(X(H, -1, r))} ${n(Y(H))}Z" fill="#d9c9a0" stroke="#a88f55" stroke-width=".3"/>`;
  s += `<path d="M${n(X(24, -1, r))} ${n(Y(24))}L${n(X(0, -1, r))} ${by}H${n(X(0, 1, r))}L${n(X(24, 1, r))} ${n(Y(24))}Z" fill="${W}"/>`;
  for (let i = 1; i <= 12; i++) { const h = H * i / 12.6; s += `<path d="M${n(X(h, 1, r) - 7)} ${n(Y(h))}H${n(X(h, 1, r) - .6)}" stroke="${h < 24 ? '#fff' : B}" stroke-width=".4"/>`; }
  const rr = r(H), id = h => rr * Math.pow(h / H, .25); s += `<path d="M${prof(id, .02, H).map(([h, q]) => `${n(cx - q * k)} ${n(Y(h))}`).join('L')}" fill="none" stroke="${R}" stroke-width=".6" stroke-dasharray="1.6 1"/>`;
  s += `<path d="M${n(X(0, 1, r) - .4)} ${by - 1.4}h4.4" stroke="${W}" stroke-width="1.4"/><path d="M${n(X(0, 1, r) + 4)} ${by - 1.4}c3 0 4 3 4.4 12" fill="none" stroke="${W2}" stroke-width="1" stroke-dasharray="1.8 1.2"/>`;
  s += TT(1, 88.5, ['red: the ideal shape'], { s: 2.9, f: R, w: 600 }) + T(cx + 30, 70, 'hole', { s: 2.9, w: 600 }) + T(cx, 18, 'marks for the hours', { s: 2.9, a: 'middle', f: B, w: 600 });
  return `<svg viewBox="0 0 100 94">${s}</svg>`;
}
// Ctesibius: constant-level tank, float and pointer
function ctesibius() {
  let s = ''; const vessel = (x, y, w, h, lv, c = '#d9c9a0') => `<path d="M${x} ${y}V${y + h}H${x + w}V${y}" fill="none" stroke="#a88f55" stroke-width="1.4"/><rect x="${x + .7}" y="${n(y + h - lv)}" width="${w - 1.4}" height="${n(lv - .7)}" fill="${W}"/>`;
  s += vessel(8, 4, 26, 13, 9) + `<path d="M21 17.4V23" stroke="${W2}" stroke-width="1.3"/>` + vessel(8, 24, 26, 22, 14) + `<path d="M21 26.4L16.4 33.6H25.6Z" fill="#8a5a24"/><path d="M34 33H39V37" fill="none" stroke="#a88f55" stroke-width="1"/>` + `<path d="M34 43.4H50V50" fill="none" stroke="${W2}" stroke-width="1.2" stroke-dasharray="1.8 1.1"/>`;
  s += vessel(40, 50, 24, 38, 21) + `<rect x="46" y="64.4" width="12" height="5" rx="1" fill="#8a5a24"/><path d="M52 64.4V26" stroke="${K}" stroke-width=".9"/><path d="M52 27L70 27" stroke="${R}" stroke-width="1"/><path d="M69 25.6L73 27L69 28.4Z" fill="${R}"/>`;
  s += `<rect x="74" y="8" width="17" height="66" rx="1" fill="#fbf6ea" stroke="${B}" stroke-width=".5"/>`; for (let i = 0; i <= 12; i++) { const y1 = 71 - i * 5, y2 = 71 - i * 4.3; s += `<path d="M74 ${n(y1)}C80 ${n(y1)} 84 ${n(y2)} 91 ${n(y2)}" fill="none" stroke="${B}" stroke-width=".35"/>`; } s += `<ellipse cx="82.5" cy="8" rx="8.5" ry="1.6" fill="#efe3c2" stroke="${B}" stroke-width=".4"/>`;
  const L = (x, y, t, o = {}) => T(x, y, t, { s: 2.9, ...o }); s += L(36, 9, 'supply') + `<circle cx="4" cy="29" r="0"/>` + L(7, 50.6, 'stopper that floats:', { w: 600 }) + L(7, 54.4, 'if the level rises,', {}) + L(7, 58.2, 'it closes the inlet', {}) + L(36, 80, 'float', { a: 'end', w: 600 }) + `<path d="M36.6 79L47 68.4" stroke="${K}" stroke-width=".25"/>` + L(82.5, 79, 'drum with', { a: 'middle' }) + L(82.5, 82.8, 'curved hours', { a: 'middle' });
  return `<svg viewBox="0 0 100 94">${s}</svg>`;
}
// Su Song's tower, cut open. After the engravings in his book of 1094, simplified
function suSong() {
  const red = '#a4372a', wood = '#c98a4b', dk = '#5b2f1c', roof = '#3e4a53'; let s = `<rect width="104" height="150" fill="#e9eef2"/><rect y="142" width="104" height="8" fill="#b9a878"/>`;
  s += `<path d="M20 142L27 50H77L84 142Z" fill="#f2e3c4" stroke="${red}" stroke-width="1.6"/><path d="M24 90H80" stroke="${red}" stroke-width="1.2"/><path d="M25.6 70H78.4" stroke="${red}" stroke-width="1"/>`;
  // platform, roof and armillary sphere
  s += `<rect x="22" y="47" width="60" height="4" fill="${red}"/>`; for (let i = 0; i <= 10; i++) s += `<path d="M${24 + i * 5.6} 41V47" stroke="${red}" stroke-width=".6"/>`; s += `<path d="M23 41H81" stroke="${red}" stroke-width=".9"/>`; for (const x of [34, 70]) s += `<path d="M${x} 47V19" stroke="${red}" stroke-width="1.4"/>`; s += `<path d="M26 20C36 18 46 14 52 8C58 14 68 18 78 20L74 16.6C64 14 57 10 52 4C47 10 40 14 30 16.6Z" fill="${roof}"/>`;
  const ring = (cx, cy, r, ry, rot, c, w) => `<ellipse cx="${cx}" cy="${cy}" rx="${r}" ry="${ry}" transform="rotate(${rot} ${cx} ${cy})" fill="none" stroke="${c}" stroke-width="${w}"/>`; s += ring(52, 32, 10, 10, 0, '#8a6a1c', 1.1) + ring(52, 32, 10, 3, 0, '#b98c24', .9) + ring(52, 32, 10, 3.4, 55, '#b98c24', .8) + ring(52, 32, 10, 3.4, -35, '#d8ab45', .8) + `<path d="M46 32L58 26" stroke="${K}" stroke-width=".9"/><path d="M52 42V47" stroke="#8a6a1c" stroke-width="1.6"/>`;
  // globe on the upper floor
  s += `<circle cx="40" cy="61" r="7.4" fill="#2f4a73"/>` + [[36, 58], [42, 56], [44, 62], [38, 65], [40, 60]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r=".6" fill="#f3e7c8"/>`).join('') + `<rect x="31.4" y="61" width="17.2" height="8" fill="${wood}" stroke="${dk}" stroke-width=".4"/>`;
  // great wheel with 36 scoops
  const cx = 57, cy = 114, r = 20; for (let i = 0; i < 36; i++) { const a = i * 10 * D, x = cx + r * Math.cos(a), y = cy + r * Math.sin(a); s += `<path d="M${n(cx + 4 * Math.cos(a))} ${n(cy + 4 * Math.sin(a))}L${n(x)} ${n(y)}" stroke="${wood}" stroke-width=".5"/><rect x="-1.4" y="-1.3" width="2.8" height="2.6" transform="translate(${n(x)} ${n(y)}) rotate(${i * 10})" fill="${i > 26 || i < 9 ? W2 : '#e6cfa3'}" stroke="${dk}" stroke-width=".25"/>`; }
  s += `<circle cx="${cx}" cy="${cy}" r="${r - 2.6}" fill="none" stroke="${dk}" stroke-width=".9"/><circle cx="${cx}" cy="${cy}" r="4" fill="${dk}"/>`;
  s += `<rect x="78" y="84" width="9" height="11" fill="${W}" stroke="${dk}" stroke-width=".6"/><path d="M79 95.4C78.6 98 78 101 77.4 106" stroke="${W2}" stroke-width="1" fill="none"/><path d="M42 92.6H72M57 88V93.4" stroke="${K}" stroke-width="1"/><path d="M57 93.4L55.6 96H58.4Z" fill="${K}"/>`;
  // shaft up to globe and sphere, pagoda with figures
  s += `<path d="M57 110V74M57 74V47M57 74H48" stroke="#8d99a3" stroke-width="1.1" fill="none"/>`; for (let i = 0; i < 5; i++) { const y = 97 + i * 9; s += `<rect x="${26.6 - i * .7}" y="${y}" width="${10.6 + i * .5}" height="9" fill="#fbf6ea" stroke="${red}" stroke-width=".6"/><path d="M${25 - i * .7} ${y}H${39}" stroke="${roof}" stroke-width="1.2"/><circle cx="${31.6 - i * .4}" cy="${y + 3.8}" r="1.1" fill="${dk}"/><path d="M${30 - i * .4} ${y + 8.6}L${31.6 - i * .4} ${y + 4.6}L${33.2 - i * .4} ${y + 8.6}Z" fill="${[red, '#2f5f93', '#3f8250', '#b98c24', '#6b4a8a'][i]}"/>`; }
  const c = (x, y, t) => `<circle cx="${x}" cy="${y}" r="2.7" fill="${K}"/>` + T(x, y + 1.15, t, { s: 3.3, w: 800, f: '#fff', a: 'middle' }); s += c(66, 27, 1) + c(51, 59, 2) + c(23, 101, 3) + c(57, 141, 4) + c(91, 90, 5) + c(76, 92.6, 6);
  return `<svg viewBox="0 0 104 150">${s}</svg>`;
}
// incense seal: one continuous trail
function incense() {
  const g = 6.2, N = 11, pts = []; // rows of a comb, joined at alternate ends, inside a border
  for (let r = 0; r < N; r++) { const y = 14 + r * g, a = [18, y], b = [86, y]; pts.push(...(r % 2 ? [b, a] : [a, b])); }
  const d = 'M' + pts.map(p => p.join(' ')).join('L'); const burnt = 7; let s = `<rect x="2" y="2" width="100" height="84" rx="3" fill="#8a7440"/><rect x="5" y="5" width="94" height="78" rx="2" fill="#d9d3c4"/>`;
  s += `<path d="${d}" fill="none" stroke="#5a3a1a" stroke-width="2.6" stroke-linejoin="round"/>`; const bp = pts.slice(0, burnt); bp.push([47, bp[burnt - 1][1]]); s += `<path d="M${bp.map(p => p.join(' ')).join('L')}" fill="none" stroke="#f4f1e8" stroke-width="2.6" stroke-linejoin="round"/>`;
  const e = bp[bp.length - 1]; s += `<circle cx="${e[0]}" cy="${e[1]}" r="1.9" fill="#ff7a1a"/><circle cx="${e[0]}" cy="${e[1]}" r="3.4" fill="#ff7a1a" opacity=".3"/><path d="M${e[0]} ${e[1] - 2}c-5-7 5-10 0-17c-4-6 4-9 1-16" fill="none" stroke="#fff" stroke-width="1.1" opacity=".9"/>`;
  for (let i = 1; i < N; i += 2) { const y = 14 + i * g - g / 2; s += `<path d="M91 ${n(y)}h4.6" stroke="${R}" stroke-width=".9"/>`; }
  return `<svg viewBox="0 0 104 88">${s}</svg>`;
}
module.exports = { earthDial, dialFace, ang, karnak, ctesibius, suSong, incense };
