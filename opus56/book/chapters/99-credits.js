const { page, credits } = require('../lib/core');
const P = 'font-size:9pt;line-height:12pt;break-inside:avoid;margin-bottom:1.7mm';
// Page numbers for the picture credits are read from the finished pages.
module.exports = pages => {
  const where = {}; for (const h of pages) { const n = +h.match(/data-n="(\d+)"/)[1]; for (const [k, c] of Object.entries(credits)) if (h.includes('images/' + c.file)) (where[k] ||= []).push(n); }
  const span = a => { const o = []; for (const n of a) { const l = o[o.length - 1]; if (l && n === l[1] + 1) l[1] = n; else o.push([n, n]); } return o.map(([a, b]) => a === 1 ? 'Cover' : a === b ? a : `${a}–${b}`).join(', '); };
  const li = Object.entries(where).sort((a, b) => a[1][0] - b[1][0]).map(([k, w]) => { const c = credits[k]; return `<p class="cap ni" style="${P}"><b>${span(w)}</b> ${c.title.replace(/(\d)-(\d)/g, '$1–$2').replace(/(\w)'(\w)/g, '$1’$2').replace(/\.$/, '')}. ${c.licence === 'Own work' ? 'Made for this book' : c.credit + '. ' + c.licence}${/^https/.test(c.source) ? `. ${c.source.replace('https://', '').replace('www.', '')}` : ''}</p>`; }).join('');
  const S = [
    ['8–9', 'Planck Collaboration 2018 (age of the Universe); JADES survey, galaxy MoM-z14.'],
    ['10–11', 'United Nations, <i>Vital Statistics Report</i> 2026; NASA (lightning, 44 flashes a second); Sender and Milo 2021 (blood cells); own calculations.'],
    ['12–13', 'Oxford English Corpus, reported by Oxford University Press, 2006.'],
    ['20–23', 'Sun and Moon computed for 2027 from the JPL ephemeris DE421.'],
    ['24–25', 'Nowell, Bahn and Le Quellec, <i>Cambridge Archaeological Journal</i> 2024; Gaffney and others, <i>Internet Archaeology</i> 34, 2013; Ray, <i>Nature</i> 337, 1989 (Newgrange); Austrian Academy of Sciences (Nebra); Magli and Belmonte, <i>Antiquity</i> 2023.'],
    ['26–27', 'Metropolitan Museum of Art (Senenmut); McMaster University, Ancient Egyptian Astronomy Database; Bultrighini, UCL (the planetary week).'],
    ['30–31', 'Stephenson, Morrison and Hohenkerk 2016; Poole, “Give us our eleven days!”, <i>Past &amp; Present</i> 149, 1995. Equinoxes computed for this book.'],
    ['32–33', 'Year numbers computed with the Python package <i>convertdate</i>; Kennett and others 2013 (Maya count).'],
    ['34–35', 'Dossier 01, section 2 (Republican calendar); History.com (letter to <i>Pravda</i>, 1929).'],
    ['36–39', 'Hose and McDougall, <i>The Pagan Tribes of Borneo</i>, 1912; Aulus Gellius 3.3 (the lines said to be by Plautus). Dial angles computed for this book.'],
    ['40–41', 'McMaster University (Karnak clepsydra); Oxford Cabinet and MacTutor, St Andrews (Ctesibius); <i>World History Encyclopedia</i> (Tower of the Winds).'],
    ['42–43', 'Freeth and others, <i>Scientific Reports</i> 11, 2021; Jones, <i>ISAW Papers</i> 17, 2020; Szigety and Arenas, arXiv 2504.00327.'],
    ['44–45', 'Oxford Cabinet (al-Jazari, incense clocks); Science Museum, London (Su Song); T. Porck, 2017 (King Alfred’s candles).'],
    ['46–49', 'Dunstable Priory annals, 1283; NIST, <i>A Walk Through Time</i>; Hoyng and Nieuwenhuizen, arXiv 1604.06681 (error of verge clocks).'],
    ['50–51', 'Linda Hall Library (Dondi); Prague City Tourism (Orloj). The dial was computed for this book from the astrolabe’s geometry at 50.1° north.'],
    ['52–55', 'Galileo to Guidobaldo del Monte, 29 November 1602; Royal Museums Greenwich; Gould, <i>The Marine Chronometer</i>, 1923; NIST. Coastlines: Natural Earth.'],
    ['56–57', 'NIST; Arnold and others, <i>Nature</i> 2026 (lutetium); Mumford, <i>Technics and Civilization</i>, 1934.'],
    ['58–61', '<i>Curtis v. March</i>, 1858; Dorchester Civic Society; Dickens, <i>Dombey and Son</i>, chapter 15. Town times computed from longitude.'],
    ['62–63', '<i>International Conference … for the Purpose of Fixing a Prime Meridian</i>, Washington 1884 (votes, letters and shipping table); French law of 9 March 1911; Royal Museums Greenwich and Science Museum (Belville).'],
    ['64–65', 'IANA time zone database 2026e, compared with 5,761 points on land; Havránek and others 2016 (44 studies of summer time).'],
    ['66–69', 'Maxwell, address to the British Association, Liverpool 1870; NIST (NIST-F4, NBS-1); BIPM, <i>The International System of Units</i>.'],
    ['70–71', 'BIPM, <i>Circular T</i> 467, and Resolutions 4 to 6 of the 28th CGPM, 2026; IERS, EOP 20 C04 (length of day, UT1).'],
    ['72–73', 'GPS.gov; R. Pogge, Ohio State University; Ashby, <i>Living Reviews in Relativity</i> 6, 2003; ENTSO-E and NPR, March 2018.'],
    ['74–75', 'Marshall and others, <i>Physical Review Letters</i> 2025; Zhang and others, <i>Nature</i> 633, 2024; Newton, <i>Principia</i>, 1687; <i>The Urantia Book</i>, 1955, paper 12.'],
    ['156–157', 'Particle Data Group 2026; Grundmann and others, <i>Science</i> 370, 2020; Ardana-Lamas and others 2025; XENON Collaboration 2022; Super-Kamiokande 2020; Adams and Laughlin 1997.'],
    ['258–269', 'Danny Rubin, interviews with Big Think and <i>The Ringer</i>, 2017; ONS National Life Tables 2023–25; Rohde, Olson and Chang, <i>Nature</i> 431, 2004; own calculations.'],
    ['282–283', '<i>The Urantia Book</i>, papers 14, 112 and 118; Williams, “The Makropulos Case”, 1973; Fung, Carstensen and Lutz 1999.']];
  return [page(300, 0, `<div class="body"><div style="grid-column:1/13"><h2 style="font-size:34pt;line-height:33pt;margin-bottom:5mm">Main sources</h2><div class="cols2" style="column-gap:8mm;hyphens:none">${S.map(([p, t]) => `<p class="cap ni" style="${P.replace('1.7mm', '2.2mm')}"><b>${p}</b> ${t}</p>`).join('')}<p class="cap ni" style="${P};margin-top:4mm">For the finished pages only. Links and confidence ratings are in the research dossiers supplied with this book.</p></div></div></div>`, { noTab: true, title: 'Main sources' }),
  page(301, 0, `<div class="body"><div style="grid-column:1/13"><h2 style="font-size:34pt;line-height:33pt;margin-bottom:5mm">Picture credits</h2><div class="cols2" style="column-gap:8mm;hyphens:none;overflow-wrap:anywhere">${li}<p class="cap ni" style="${P}"><b>Diagrams, maps and charts</b> Drawn for this book. Coastlines: Natural Earth.</p></div></div></div>`, { noTab: true, title: 'Picture credits' })]; };
