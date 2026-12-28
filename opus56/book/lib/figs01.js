// Diagrams for chapter 1. Sky data for 2027 computed with JPL DE421 (tools/data.py).
const { T, TT, img } = require('./core'); const SKY = require('../data/sky2027.json'); const n = v => +v.toFixed(2), D = Math.PI / 180;
const MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], LEN = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
const doy = (m, d) => LEN.slice(0, m).reduce((a, b) => a + b, 0) + d - 1;
function gear(cx, cy, r, t, fill, ph = 0, hole = .16) { // toothed wheel outline
  const a = [], th = Math.min(2.6, r * .16); for (let i = 0; i < t; i++) for (const [f, k] of [[0, 0], [.18, 0], [.32, 1], [.6, 1], [.74, 0]]) { const an = (ph + (i + f) / t) * 2 * Math.PI, R = r - th / 2 + k * th; a.push(`${n(cx + R * Math.sin(an))} ${n(cy - R * Math.cos(an))}`); }
  return `<path d="M${a.join('L')}Z M${cx - r * hole} ${cy}a${r * hole} ${r * hole} 0 1 0 ${2 * r * hole} 0a${r * hole} ${r * hole} 0 1 0 ${-2 * r * hole} 0Z" fill="${fill}" fill-rule="evenodd"/>`;
}
const threeWheels = () => `<svg viewBox="0 0 104 92">${gear(66, 46, 36, 48, '#e39b12', 0, .1)}${gear(20.5, 28, 13.4, 18, '#7f5200', .02, .12)}${gear(17.4, 57.5, 5.4, 9, '#15171d', .06, .16)}
${T(66, 31, 'the year', { s: 4.4, w: 800, a: 'middle' })}${T(66, 60.5, '365.2422', { s: 7.4, w: 800, a: 'middle', st: 86 })}${T(66, 66, 'days', { s: 3.4, a: 'middle' })}
${T(20.5, 24.3, 'the month', { s: 2.7, w: 700, a: 'middle', f: '#fff' })}${T(20.5, 33.8, '29.5306', { s: 3.9, w: 800, a: 'middle', f: '#fff', st: 86 })}
${T(17.4, 69, 'the day', { s: 3.4, w: 700, a: 'middle' })}</svg>`;
function moonsVsYear() {
  const k = 206 / 372, m = 29.530589; let s = '';
  for (let i = 0; i < 12; i++) s += `<rect x="${n(i * m * k)}" y="0" width="${n(m * k - .5)}" height="8.6" fill="#7f5200"/>` + T((i + .5) * m * k, 5.7, i + 1, { s: 3.4, w: 700, f: '#fff', a: 'middle' });
  const a = 12 * m * k, b = 365.2422 * k; s += `<rect x="${n(a)}" y="0" width="${n(b - a)}" height="8.6" fill="none" stroke="#c8321e" stroke-width=".5" stroke-dasharray="1.2 .8"/><rect x="0" y="11" width="${n(b)}" height="8.6" fill="#e39b12"/>` + T(3, 16.8, 'one year', { s: 3.6, w: 700 }) + `<path d="M${n((a + b) / 2)} 9V24" stroke="#c8321e" stroke-width=".4"/>` + T(b, 27.6, '10.9 days left over', { s: 3.6, w: 700, f: '#c8321e', a: 'end' });
  return `<svg viewBox="0 0 206 29">${s}</svg>`;
}
// ---- every Moon of 2027: one column a month, one row a day ----
function moonPage() {
  const X0 = 26, DX = 17.9, Y0 = 45, DY = 7.42, r = 3.4; let s = '', id = 0;
  s += `<defs><clipPath id="mc"><circle r="${r}"/></clipPath><g id="mn"><image href="images/moon.jpg" x="${-r}" y="${-r}" width="${2 * r}" height="${2 * r}" clip-path="url(#mc)"/></g></defs>`;
  for (let d = 0; d < 31; d++) s += T(17.5, Y0 + d * DY + 1, d + 1, { s: 2.7, f: '#8f96a8', a: 'end' });
  const full = [], nw = []; for (let i = 0; i < 365; i++) { const a = SKY.moon[i], b = SKY.moon[(i + 1) % 365], p = SKY.moon[(i + 364) % 365]; const near = (v, t) => Math.abs(((v - t + 540) % 360) - 180); if (near(a, 180) <= near(b, 180) && near(a, 180) < near(p, 180) && near(a, 180) < 9) full.push(i); if (near(a, 0) <= near(b, 0) && near(a, 0) < near(p, 0) && near(a, 0) < 9) nw.push(i); }
  for (let m = 0; m < 12; m++) { const x = X0 + m * DX; s += T(x, Y0 - 7, MON[m].slice(0, 3), { s: 3.2, w: 700, f: '#fff', a: 'middle' });
    for (let d = 0; d < LEN[m]; d++) { const i = doy(m, d + 1), a = SKY.moon[i], y = Y0 + d * DY, wax = a < 180, c = Math.cos(a * D), rx = Math.max(.01, Math.abs(c) * r), R = r + .06; const isF = full.includes(i), isN = nw.includes(i);
      s += `<g transform="translate(${n(x)} ${n(y)})"><use href="#mn"/><path transform="scale(${wax ? 1 : -1} 1)" d="M0 ${-R}A${R} ${R} 0 0 0 0 ${R}A${n(rx)} ${R} 0 0 ${c > 0 ? 0 : 1} 0 ${-R}Z" fill="#10142480"/><path transform="scale(${wax ? 1 : -1} 1)" d="M0 ${-R}A${R} ${R} 0 0 0 0 ${R}A${n(rx)} ${R} 0 0 ${c > 0 ? 0 : 1} 0 ${-R}Z" fill="#0c0f1c" opacity=".86"/>${isF ? `<circle r="${r + .75}" fill="none" stroke="#f0b64a" stroke-width=".45"/>` : ''}${isN ? `<circle r="${r}" fill="none" stroke="#5b6377" stroke-width=".25"/>` : ''}</g>`; } }
  return { svg: `<svg viewBox="0 0 250 300" class="abs" style="left:0;top:0;width:250mm;height:300mm" data-ok>${s}</svg>`, full, nw };
}
// ---- the analemma, drawn to true scale above the southern horizon at Greenwich ----
function analemma() {
  const K = 3.42, X = (al, az) => 128 + (az - 180) * Math.cos(al * D) * K, Y = al => 272 - al * K; let s = '';
  s += `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d4f9e"/><stop offset=".55" stop-color="#5f9bd6"/><stop offset=".9" stop-color="#d9e7ee"/><stop offset="1" stop-color="#f6e3b8"/></linearGradient></defs><rect x="-1" y="-1" width="252" height="302" fill="url(#sk)"/>`;
  for (const al of [10, 20, 30, 40, 50, 60]) s += `<path d="M0 ${n(Y(al))}H250" stroke="#fff" stroke-width=".2" opacity=".5"/>` + T(9, Y(al) - 1.2, al + '°', { s: 3, f: '#fff', w: 600 });
  s += `<path d="M128 ${n(Y(64.5))}V${n(Y(0))}" stroke="#fff" stroke-width=".3" stroke-dasharray="1.4 1.1"/>` + T(130, Y(64), 'due south', { s: 3.2, f: '#fff', w: 600 });
  s += `<path d="M${SKY.sun.map(q => `${n(X(q[2], q[3]))} ${n(Y(q[2]))}`).join('L')}Z" fill="none" stroke="#ffe9a8" stroke-width=".35"/>`;
  for (let i = 0; i < 365; i += 5) { const q = SKY.sun[i]; s += `<circle cx="${n(X(q[2], q[3]))}" cy="${n(Y(q[2]))}" r="1.02" fill="#ffd34d"/>`; } // the real Sun is 0.53 degrees across
  const L = [[0, 1, '1 January', 1], [1, 11, '11 February', -1, 'sundial 14 min slow'], [3, 15, '15 April', 1, 'sundial and clock agree'], [4, 14, '14 May', 1, 'sundial 4 min fast'], [5, 21, '21 June', 1, 'highest noon'], [6, 26, '26 July', -1, 'sundial 6½ min slow'], [8, 1, '1 September', -1, 'they agree again'], [10, 3, '3 November', 1, 'sundial 16 min fast'], [11, 22, '22 December', 1, 'lowest noon']];
  for (const [m, d, t, side, x] of L) { const q = SKY.sun[doy(m, d)], px = X(q[2], q[3]), py = Y(q[2]), tx = side > 0 ? 160 : 96; const dy = t === '1 January' ? -5 : t === '22 December' ? 5 : t === '15 April' ? 2.2 : t === '1 September' ? 2.2 : 0; s += `<path d="M${n(px + side * 1.8)} ${n(py)}L${tx - side * 1.6} ${n(py + dy)}" stroke="#15171d" stroke-width=".28"/><circle cx="${n(px)}" cy="${n(py)}" r="1.5" fill="#fff" stroke="#e39b12" stroke-width=".7"/>` + T(tx, py + dy + 1.1, t, { s: 3.7, w: 700, a: side > 0 ? 'start' : 'end' }) + (x ? T(tx, py + dy + 5.4, x, { s: 3, a: side > 0 ? 'start' : 'end' }) : ''); }
  // horizon: Greenwich Park skyline, simplified
  s += `<path d="M-1 ${n(Y(1.2))}C20 ${n(Y(2.4))} 40 ${n(Y(1.5))} 62 ${n(Y(2))}C80 ${n(Y(2.6))} 96 ${n(Y(1.4))} 125 ${n(Y(1.2))}C150 ${n(Y(1))} 176 ${n(Y(2.6))} 200 ${n(Y(1.8))}C220 ${n(Y(1.2))} 238 ${n(Y(2.4))} 252 ${n(Y(1.6))}V302H-1Z" fill="#26331f"/>`;
  return `<svg viewBox="0 0 250 300" class="abs" style="left:0;top:0;width:250mm;height:300mm">${s}</svg>`;
}
// ---- equation of time and its two causes ----
function eot() {
  const W = 206, k = W / 365, y = v => 53 - v * 2.75; let s = `<rect x="0" y="0" width="${W}" height="104" fill="#fdf2dc"/>`; let x = 0;
  for (const v of [15, 10, 5, 0, -5, -10, -15]) s += `<path d="M0 ${n(y(v))}H${W}" stroke="${v ? '#e4d3ab' : '#15171d'}" stroke-width="${v ? .25 : .4}"/>` + (v ? T(1.2, y(v) - .9, (v > 0 ? '+' : '−') + Math.abs(v) + (v === 15 ? ' minutes' : ''), { s: 2.7, f: '#4a4f5c' }) : '');
  LEN.forEach((l, i) => { s += T(x + l * k / 2, 102, MON[i].slice(0, 3), { s: 2.9, w: 600, a: 'middle', f: '#4a4f5c' }); x += l * k; if (i < 11) s += `<path d="M${n(x)} 97V99" stroke="#7f5200" stroke-width=".25"/>`; });
  const P = f => 'M' + Array.from({ length: 365 }, (_, i) => `${n(i * k)} ${n(y(f(i)))}`).join('L'), ecc = i => -7.66 * Math.sin((i - 2) / 365.25 * 2 * Math.PI), obl = i => 9.86 * Math.sin(2 * ((i - 2) / 365.25 * 2 * Math.PI) + 3.5932);
  let err = 0; for (let i = 0; i < 365; i++) err = Math.max(err, Math.abs(ecc(i) + obl(i) - SKY.sun[i][0])); if (err > .9) throw new Error('equation of time parts do not add up: ' + err);
  s += `<path d="${P(ecc)}" fill="none" stroke="#1f4fe0" stroke-width=".55" stroke-dasharray="1.6 1"/><path d="${P(obl)}" fill="none" stroke="#c01f74" stroke-width=".55" stroke-dasharray=".5 .8" stroke-linecap="round"/><path d="${P(i => SKY.sun[i][0])}" fill="none" stroke="#e39b12" stroke-width="1.5"/>`;
  s += T(150, y(13.6), 'sundial minus clock', { s: 3.5, w: 700, f: '#7f5200', a: 'end' }) + T(128, y(6.6), 'the orbit is an ellipse', { s: 3.2, w: 600, f: '#1f4fe0', a: 'end' }) + T(72, y(10.9), 'the axis is tilted', { s: 3.2, w: 600, f: '#c01f74', a: 'middle' });
  return `<svg viewBox="0 0 ${W} 104">${s}</svg>`;
}
// ---- sidereal and solar day ----
function twoDays() {
  const sx = 18, sy = 27, R = 104, P = a => ({ x: sx + R * Math.cos(a * D), y: sy - R * Math.sin(a * D) }), sun = { x: sx, y: sy }, a = P(-9.5), b = P(9.5); const to = (p, q, l) => { const d = Math.hypot(q.x - p.x, q.y - p.y); return { x: p.x + (q.x - p.x) / d * l, y: p.y + (q.y - p.y) / d * l }; };
  let s = `<rect width="216" height="54" fill="#fdf2dc"/><circle cx="${sx}" cy="${sy}" r="9" fill="#e39b12"/>` + T(sx, sy + 14, 'Sun', { s: 3.4, w: 700, a: 'middle' }) + `<path d="M${n(P(-15).x)} ${n(P(-15).y)}A${R} ${R} 0 0 0 ${n(P(15).x)} ${n(P(15).y)}" fill="none" stroke="#b9a878" stroke-width=".4"/>`;
  for (const p of [a, b]) { const q = to(p, sun, R - 11); s += `<path d="M${n(p.x)} ${n(p.y)}L${n(q.x)} ${n(q.y)}" stroke="#e39b12" stroke-width=".35" stroke-dasharray="1.4 1.2"/><circle cx="${n(p.x)}" cy="${n(p.y)}" r="7" fill="#5f8fc4"/>`; }
  const m1 = to(a, sun, 15), v = { x: m1.x - a.x, y: m1.y - a.y }, m3 = to(b, sun, 15), pin = (p, q, c) => `<path d="M${n(p.x)} ${n(p.y)}L${n(q.x)} ${n(q.y)}" stroke="${c}" stroke-width="1.2" stroke-linecap="round"/><circle cx="${n(q.x)}" cy="${n(q.y)}" r="1.3" fill="${c}"/>`;
  s += pin(a, m1, '#15171d') + pin(b, m3, '#c8321e') + pin(b, { x: b.x + v.x, y: b.y + v.y }, '#15171d');
  s += T(a.x + 11, a.y - 1, 'Noon today', { s: 3.6, w: 700 }) + T(a.x + 11, a.y + 3.4, 'The pin points straight at the Sun.', { s: 3.1 }) + T(b.x + 11, b.y - 4.6, 'One full turn later', { s: 3.6, w: 700 }) + T(b.x + 11, b.y - .2, 'The pin (black) points the same way as before.', { s: 3.1 }) + T(b.x + 11, b.y + 3.9, 'For noon it must turn on to the red line:', { s: 3.1 }) + T(b.x + 11, b.y + 8, 'four more minutes.', { s: 3.1, w: 700, f: '#c8321e' });
  return `<svg viewBox="0 0 216 54">${s}</svg>`;
}
// ---- Newgrange in section, passage and chamber roughly to scale ----
function newgrange() {
  const k = 5.4, gx = 176, gy = 66, X = m => gx - m * k, Y = m => gy - m * k; // metres from the entrance, height above the entrance floor
  let s = `<defs><linearGradient id="bm" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#ffd34d"/><stop offset="1" stop-color="#ffe9a8"/></linearGradient></defs><rect x="0" y="0" width="216" height="80" fill="#c7dcea"/><circle cx="216" cy="${n(Y(1.5))}" r="13" fill="#ffd34d" opacity=".55"/><circle cx="216" cy="${n(Y(1.5))}" r="7.4" fill="#fff3c4"/>`;
  s += `<path d="M0 ${n(Y(11.2))}C40 ${n(Y(11.6))} 90 ${n(Y(10))} ${n(X(6))} ${n(Y(6))}C${n(X(2))} ${n(Y(4.6))} ${n(X(-.2))} ${n(Y(3.6))} ${n(X(-.3))} ${n(Y(2.8))}L${n(X(-.3))} ${n(Y(-.2))}H0Z" fill="#7c8a55"/><path d="M0 ${n(Y(10.5))}C40 ${n(Y(10.9))} 90 ${n(Y(9.3))} ${n(X(6))} ${n(Y(5.4))}C${n(X(2.2))} ${n(Y(4.1))} ${n(X(.4))} ${n(Y(3.2))} ${n(X(.1))} ${n(Y(2.6))}L${n(X(.1))} ${n(Y(-.2))}H0Z" fill="#a08c6c"/><rect x="0" y="${gy}" width="216" height="14" fill="#5d5138"/>`;
  // floor rises about 2 m; passage 19 m, chamber beyond with a 6 m corbelled vault
  const fl = m => Math.max(0, Math.min(1.9, m * .1)); const up = [[0, 1.55], [6, 2.2], [12, 3], [18.4, 3.6], [19, 4.4], [20.3, 6.6], [21.3, 8], [22, 8], [23, 6.4], [24.2, 4.2], [24.3, 1.9]];
  s += `<path d="M${[[0, -.02], ...up].map(p => `${n(X(p[0]))} ${n(Y(p[1]))}`).join('L')}L${n(X(19))} ${n(Y(1.9))}L${n(X(0))} ${n(Y(-.02))}Z" fill="#241d14"/><path d="M${n(X(24.3))} ${n(Y(1.9))}H${n(X(19))}L${gx} ${gy}V${gy + .4}L0 ${gy + .4}V${n(Y(1.9))}Z" fill="#8a7755"/>`;
  s += `<path d="M${n(X(0))} ${n(Y(2.62))}L${n(X(0))} ${n(Y(2.42))}L${n(X(23.8))} ${n(Y(1.94))}L${n(X(21.6))} ${n(Y(1.98))}Z" fill="url(#bm)"/><path d="M216 ${n(Y(1.75))}L${n(X(0))} ${n(Y(2.62))}L${n(X(0))} ${n(Y(2.42))}L216 ${n(Y(1.35))}Z" fill="#ffd34d" opacity=".55"/><rect x="${n(X(1.4))}" y="${n(Y(3.05))}" width="${n(1.7 * k)}" height="${n(.42 * k)}" fill="#5f6470"/><rect x="${n(X(1))}" y="${n(Y(2.42))}" width="${n(1.2 * k)}" height="${n(.5 * k)}" fill="#5f6470"/>`;
  const lab = (x, y, tx, ty, a, t, u, f = '#15171d') => `<path d="M${n(x)} ${n(y)}L${tx} ${ty}" stroke="${f}" stroke-width=".3"/><circle cx="${n(x)}" cy="${n(y)}" r=".8" fill="${f}"/>` + T(tx + (a === 'end' ? -1.2 : 1.2), ty + 1, t, { s: 3.2, w: 700, a, f }) + (u ? T(tx + (a === 'end' ? -1.2 : 1.2), ty + 4.6, u, { s: 2.7, a, f }) : '');
  s += lab(X(.4), Y(2.55), 184, 34, 'start', 'Roof-box', 'a slit 20 cm high') + lab(X(21.6), Y(6.4), 28, 40, 'end', '', '') + T(27, 36, 'Chamber', { s: 3.2, w: 700, a: 'end', f: '#fff' }) + T(27, 40, 'roof 6 m high', { s: 2.7, a: 'end', f: '#fff' }) + T(X(9.5), Y(.2) + 8.6, 'Passage: 19 metres. Its floor climbs about 2 metres on the way in.', { s: 2.9, f: '#fff', a: 'middle', w: 600 }) + T(188, gy + 8.6, 'Entrance', { s: 2.9, w: 700, f: '#fff', a: 'middle' });
  return `<svg viewBox="0 0 216 80">${s}</svg>`;
}
const bone = () => { let s = `<path d="M3 13C1 9 5 5 9 7C40 4 70 5 98 8L101 10L99 14L96 17C68 19 36 20 10 18C5 20 1 17 3 13Z" fill="#e2cf9f" stroke="#9a7b43" stroke-width=".4"/>`; for (let i = 0; i < 29; i++) { const x = 12 + i * 2.95 + Math.sin(i * 2.3) * .35; s += `<path d="M${n(x)} ${n(6.6 + Math.sin(i) * .3)}l${n(Math.sin(i * 1.7) * .4)} 3.6" stroke="#5a3d12" stroke-width=".55" stroke-linecap="round"/>`; } return `<svg viewBox="0 0 104 23">${s}</svg>`; };
const pits = () => { const R = [2, 2.4, 1.9, 2.6, 2.9, 4.2, 2.6, 2.4, 2.9, 2.2, 2, 1.7]; let s = `<rect width="104" height="23" fill="#7c8a55"/>`; R.forEach((r, i) => { const t = (i - 5.5) / 5.5; s += `<circle cx="${n(52 + t * 44)}" cy="${n(15.5 - 7.5 * (1 - t * t))}" r="${r}" fill="#3a3122" stroke="#b9a878" stroke-width=".4"/>`; }); return `<svg viewBox="0 0 104 23">${s}</svg>`; };
// ---- the Nebra disc, redrawn; star positions approximate ----
function nebra() {
  const G = '#e8b23a', st = [[-.18, .82], [.12, .86], [.42, .72], [-.52, .66], [-.72, .4], [.66, .5], [.32, .46], [-.3, .56], [.78, .16], [-.82, .06], [-.62, -.34], [.74, -.22], [.56, -.46], [-.42, -.58], [-.12, -.42], [.28, -.44], [.12, -.18], [-.02, .3], [.16, .62], [-.78, -.22], [.5, .24], [.42, -.66], [-.26, -.78], [.58, .0], [-.46, .42]].filter(([x, y]) => Math.hypot(x + .36, y - .06) > .31 && Math.hypot(x - .33, y - .04) > .3);
  let s = `<defs><radialGradient id="pt" cx=".42" cy=".38" r=".75"><stop offset="0" stop-color="#4f8f7c"/><stop offset=".6" stop-color="#2f6a5d"/><stop offset="1" stop-color="#17423a"/></radialGradient><clipPath id="nb"><circle r="99"/></clipPath></defs><circle r="100" fill="url(#pt)"/><circle r="99" fill="none" stroke="#8ec2ae" stroke-width="1" stroke-dasharray="1 5.9"/>`;
  s += `<circle cx="-36" cy="-6" r="27" fill="${G}"/><path d="M45 -33A30 30 0 1 1 45 25A24 24 0 1 0 45 -33Z" transform="rotate(8 33 -4)" fill="${G}"/>`;
  st.forEach(([x, y]) => s += `<circle cx="${n(x * 100)}" cy="${n(-y * 100)}" r="3.5" fill="${G}"/>`); const pl = [[2, -48], ...[0, 1, 2, 3, 4, 5].map(i => [2 + 9.5 * Math.sin(i * 60 * D), -48 - 9.5 * Math.cos(i * 60 * D)])]; pl.forEach(([x, y]) => s += `<circle cx="${n(x)}" cy="${n(y)}" r="3" fill="${G}"/>`);
  const arc = (a0, a1, r0, r1) => { const p = (a, r) => `${n(r * Math.cos(a * D))} ${n(r * Math.sin(a * D))}`; return `M${p(a0, r1)}A${r1} ${r1} 0 0 1 ${p(a1, r1)}L${p(a1, r0)}A${r0} ${r0} 0 0 0 ${p(a0, r0)}Z`; };
  s += `<path d="${arc(-41, 41, 87, 97)}" fill="${G}"/><path d="${arc(139, 221, 87, 97)}" fill="none" stroke="${G}" stroke-width=".9" stroke-dasharray="3 2.4"/><path d="M-37 72C-22 92 22 92 37 72L43 78C26 102 -26 102 -43 78Z" fill="${G}"/>`;
  s += `<path d="M0 0L${n(118 * Math.cos(41 * D))} ${n(-118 * Math.sin(41 * D))}M0 0L${n(118 * Math.cos(41 * D))} ${n(118 * Math.sin(41 * D))}" stroke="#fff" stroke-width=".7" stroke-dasharray="2.4 2"/><path d="M${n(108 * Math.cos(41 * D))} ${n(-108 * Math.sin(41 * D))}A108 108 0 0 1 ${n(108 * Math.cos(41 * D))} ${n(108 * Math.sin(41 * D))}" fill="none" stroke="#fff" stroke-width=".7"/>` + T(113, 3, '82°', { s: 10, w: 800, f: '#fff' });
  return `<svg viewBox="-104 -104 246 208">${s}</svg>`;
}
// ---- why the days come in the order they do ----
function weekWheel() {
  const P = [['Saturn', 'Saturday'], ['Jupiter', 'Thursday'], ['Mars', 'Tuesday'], ['Sun', 'Sunday'], ['Venus', 'Friday'], ['Mercury', 'Wednesday'], ['Moon', 'Monday']], R = 60, c = i => [100 + R * Math.sin(i * 2 * Math.PI / 7), 92 - R * Math.cos(i * 2 * Math.PI / 7)]; let s = `<circle cx="100" cy="92" r="${R}" fill="none" stroke="#7d8290" stroke-width=".5" stroke-dasharray="1.4 1.4"/>`;
  for (let k = 0; k < 7; k++) { const a = c((3 * k) % 7), b = c((3 * k + 3) % 7), d = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d], p = [a[0] + u[0] * 13, a[1] + u[1] * 13], q = [b[0] - u[0] * 14.5, b[1] - u[1] * 14.5]; s += `<path d="M${n(p[0])} ${n(p[1])}L${n(q[0])} ${n(q[1])}" stroke="#e39b12" stroke-width="1.3"/><path d="M${n(q[0] + u[0] * 2.6)} ${n(q[1] + u[1] * 2.6)}L${n(q[0] - u[1] * 1.9)} ${n(q[1] + u[0] * 1.9)}L${n(q[0] + u[1] * 1.9)} ${n(q[1] - u[0] * 1.9)}Z" fill="#e39b12"/>`; }
  const pu = [0, 5, 3, 1, 6, 4, 2]; P.forEach(([pl, dy], i) => { const [x, y] = c(i), k = [0, 5, 3, 1, 6, 4, 2][i]; s += `<circle cx="${n(x)}" cy="${n(y)}" r="12" fill="${pl === 'Sun' ? '#e39b12' : '#15171d'}"/>` + T(x, y - .6, pl, { s: 3.9, w: 800, a: 'middle', f: pl === 'Sun' ? '#15171d' : '#fff' }) + T(x, y + 4, dy, { s: 2.9, a: 'middle', f: pl === 'Sun' ? '#15171d' : '#fff' }) + `<circle cx="${n(100 + (R + 17) * Math.sin(i * 2 * Math.PI / 7))}" cy="${n(92 - (R + 17) * Math.cos(i * 2 * Math.PI / 7))}" r="3.2" fill="#fff" stroke="#15171d" stroke-width=".4"/>` + T(100 + (R + 17) * Math.sin(i * 2 * Math.PI / 7), 93.2 - (R + 17) * Math.cos(i * 2 * Math.PI / 7), i + 1, { s: 3.4, w: 700, a: 'middle' }); });
  return `<svg viewBox="12 8 176 162">${s}</svg>`;
}
module.exports = { gear, threeWheels, moonsVsYear, moonPage, analemma, eot, twoDays, newgrange, bone, pits, nebra, weekWheel, MON, LEN, doy, SKY };
