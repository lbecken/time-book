// Geometry of the Prague astrolabe dial: stereographic projection from the north celestial pole.
const D = Math.PI / 180, PHI = 50.087, EPS = 23.44;
const r = dec => Math.tan((45 + dec / 2) * D);            // equator = 1, south pole = 0
const R = r(EPS);                                          // outer edge: tropic of Cancer
const alt = h => { const t = r(h - 90 + PHI), b = r(h + 90 - PHI); return { cy: (b - t) / 2, r: (b + t) / 2 }; }; // y down, noon at top
// ecliptic circle for local sidereal time (deg): offset toward the summer solstice point
const ecl = lst => { const off = (R - r(-EPS)) / 2, rad = (R + r(-EPS)) / 2, H = (lst - 90) * D; return { cx: off * Math.sin(H), cy: -off * Math.cos(H), r: rad }; };
const eq = lon => { const l = lon * D, dec = Math.asin(Math.sin(EPS * D) * Math.sin(l)) / D, ra = Math.atan2(Math.cos(EPS * D) * Math.sin(l), Math.cos(l)) / D; return { ra: (ra + 360) % 360, dec }; };
const pt = (ra, dec, lst) => { const H = (lst - ra) * D; return { x: r(dec) * Math.sin(H), y: -r(dec) * Math.cos(H) }; };
module.exports = { r, R, alt, ecl, eq, pt, D };
