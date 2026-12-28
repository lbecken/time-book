# 03 - DEEP TIME AND THE SCALES OF TIME: verified fact dossier

Confidence: **H** (primary or authoritative source checked) / **M** (secondary source, or search extract only) / **L** (weak or disputed). **[calc]** = computed here in Python (year = 365.25 d; CODATA constants). **[GK]** = standard textbook value, not re-checked online: verify before printing. Ga / Ma / ka = billion / million / thousand years ago. Research date: 28 Dec 2026.

---

## 1. HOW DEEP TIME WAS DISCOVERED

### From scripture to strata
- **Ussher** (*Annales*, 1650; English 1658) put the beginning of time at nightfall before Sunday 23 October in year 710 of the Julian Period, which is 4004 BC. He chose the Sunday nearest the autumn equinox. He wove together Babylonian, Egyptian and biblical chronology, not just the "begats". [source: Pogge, Ohio State, https://www.astronomy.ohio-state.edu/pogge.1/Ast161/Unit5/ussher.html] (H)
- **Steno** (1669): when the lowest layer formed, none of the upper layers existed. This is superposition, the first rule for reading time in rock. [source: UCMP Berkeley, https://www.ucmp.berkeley.edu/history/steno.html] (H)
- **Buffon** heated iron spheres, timed their cooling and scaled up to the Earth: about 75,000 years. A figure of 74,047 appears in his 1775 work. The popular 74,832 is credited to *Epoques de la nature* (1778) by secondary sources only; I could not confirm it in the French text. [source: Comptes Rendus Geoscience 2017, https://comptes-rendus.academie-sciences.fr/geoscience/articles/10.1016/j.crte.2017.08.002/ ; Europeana, https://www.europeana.eu/stories/le-comte-de-buffon] (H for "about 75,000", M for 74,832)
- His manuscripts privately considered about 3 million years. [source: Geoscientist, Apr 2018, https://www.geolsoc.org.uk/Geoscientist/Archive/April-2018/Buffon-the-geologist] (M)
- **Hutton** read his theory in 1785 and published it in 1788, the year he took Playfair and James Hall by boat to **Siccar Point**: gently tilted red sandstone lying on upended, eroded greywacke. Two cycles of deposition, uplift and erosion in one cliff. Quotations in section 8. [source: NCSE, https://ncse.ngo/siccar-point] (H)
- **Lyell**, *Principles of Geology* (1830-33), made slow, present-day causes the working rule of geology. Darwin took it on the *Beagle*. (H; Beagle detail [GK])
- "Deep time" as a phrase: John McPhee, *Basin and Range* (1981). [source: https://en.wikipedia.org/wiki/Deep_time] (M)

### Physics against geology
- **Darwin** (1859, p. 287) calculated that eroding the Weald took "306,662,400 years; or say three hundred million years", assuming a 500-ft cliff retreating one inch a century. He hedged it in 1860 and deleted it in 1861. To Lyell: "The confounded Wealden calculation, to be struck out." [source: Darwin Online variorum, https://darwin-online.org.uk/Variorum/1859/1859-287-c-1861.html ; letter 2989, https://www.darwinproject.ac.uk/letter/?docId=letters/DCP-LETT-2989.xml] (H)
- **A detail few books use:** in 1859 Darwin wrote that the mind cannot grasp "a hundred million years". Under pressure from Kelvin this became "even ten million years" (1869), then "even a million years" (1872). His sense of time shrank edition by edition. [source: variorum p. 481, https://darwin-online.org.uk/Variorum/1859/1859-481-s.html] (H)
- **Kelvin** (1862) treated Earth as a cooling solid: best value 98 million years, limits 20 to 400 million. By 1897: "more than twenty and less than forty", probably nearer twenty. [source: Kelvin 1862, https://zapatopi.net/kelvin/papers/on_the_secular_cooling_of_the_earth.html ; Chamberlin 1899, https://opac.geologie.ac.at/ais312/dokumente/Chamberlin_1899_LordKelvin.pdf] (H)
- **Perry** (1895), Kelvin's former assistant, showed that a convecting interior breaks the calculation and allows ages in the billions. He was ignored. Adding radioactive heat to Kelvin's model does *not* rescue it: his main error was the rigid interior. [source: England, Molnar & Richter 2007, https://www.geosociety.org/gsatoday/archive/17/1/pdf/i1052-5173-17-1-4.pdf] (H; "former assistant" [GK])
- **Rutherford** at the Royal Institution, 20 May 1904, saw Kelvin in the audience and credited him with having allowed for "no new source" of heat. He told the story years later, and polished it. [source: Eve, *Rutherford*, 1939, p. 107, https://archive.org/details/in.ernet.dli.2015.80800] (H that he told it, M on detail). Useful link to the Christmas Lectures: same institution.
- **Holmes** (*The Age of the Earth*, 1913) gave the oldest rocks about 1,600 Myr from uranium-lead. [source: https://gutenberg.org/ebooks/78241] (H)
- **Clair Patterson** (1956), using lead isotopes in meteorites, chiefly Canyon Diablo iron: **4.55 +/- 0.07 billion years**. The modern anchor is the oldest Solar System solids, 4,567.30 +/- 0.16 Ma. [source: Patterson 1956, doi 10.1016/0016-7037(56)90036-9 ; ICS change log, https://stratigraphy.org/ICSchart/ChangeLog2012-2026.txt] (H)

**Chart idea: estimates of Earth's age.** 1650: ~5,650 yr. 1775-78: ~75,000 yr. 1859: >300 Myr. 1862: 98 Myr. 1897: 20-40 Myr. 1913: >1,600 Myr. 1956: 4,550 Myr. The curve goes *backwards* between 1859 and 1897.

### Clocks in the rock
- **Principle.** A nucleus does not age: its chance of decay per unit time is constant. After n half-lives, (1/2)^n of the parent remains. Age = (t_half / ln 2) x ln(1 + daughter/parent), if the sample stayed closed and any initial daughter is known. [source: USGS, https://pubs.usgs.gov/gip/geotime/radiometric.html] (H)

| Parent -> daughter | Half-life | Good for | Source |
|---|---|---|---|
| Carbon-14 -> nitrogen-14 | 5,700 +/- 30 yr | once-living matter to ~50-55 kyr | https://en.wikipedia.org/wiki/Carbon-14 (M) |
| Uranium-235 -> lead-207 | 704 Myr | zircons | USGS (H) |
| Potassium-40 -> argon-40 (+ calcium-40) | 1.25 Gyr | volcanic rock, hominin sites | USGS (H) |
| Uranium-238 -> lead-206 | 4.468 Gyr | zircons, meteorites | doi 10.1515/pac-2021-1202 (H) |
| Rubidium-87 -> strontium-87 | 49.61 +/- 0.16 Gyr | old crust (older texts: 48.8) | doi 10.1016/j.gca.2015.05.025 (H) |

- C-14 traps: labs still *report* ages with Libby's 5,568-yr half-life by convention, then calibrate; many texts use 5,730. [GK]

### Clocks that count
- **Tree rings:** absolutely dated Hohenheim oak-pine chronology, 12,460 years, back to 10,461 BC. [source: Friedrich et al. 2004, https://www.cambridge.org/core/product/41104F23F7389472787A965C7AD6D702] (H)
- **IntCal20** calibrates radiocarbon to 55,000 years; tree-ring based to about 13,910 cal BP. [source: Reimer et al. 2020, doi 10.1017/RDC.2020.41] (H)
- **Varves:** Lake Suigetsu, Japan, gives a wholly terrestrial radiocarbon record from 11.2 to 52.8 kyr. [source: Bronk Ramsey et al. 2012, doi 10.1126/science.1226660] (H)
- **Ice:** EPICA Dome C reaches 800,000 years. **Beyond EPICA** hit bedrock at 2,800 m in January 2025, with a continuous record to at least 1.2 Myr; near the bottom one metre holds up to 13,000 years. No full peer-reviewed chronology found as of December 2026. [source: AWI, https://www.awi.de/en/about-us/service/press/single-view/default-aa218fdf7a54b0dc4a421a5cca86aef5-2.html] (H)
- **Oldest directly dated ice:** 6 Myr, Allan Hills, Antarctica: discontinuous snapshots, not a continuous record. [source: Shackleton et al. 2025, doi 10.1073/pnas.2502681122] (H)
- **Oldest pieces of Earth:** Jack Hills zircon, 4.404 +/- 0.008 Ga; the most rigorously tested grain is 4.374 Ga. Oldest rocks: Acasta gneiss ~4.03 Ga; Nuvvuagittuq intrusions 4.16 Ga (2025, contested). [source: Wilde et al. 2001, doi 10.1038/35051550 ; Valley et al. 2014, doi 10.1038/ngeo2075 ; Sole et al. 2025, doi 10.1126/science.ads8461] (H)

---

## 2. FIRST MOMENTS

- **Age of the Universe: 13.787 +/- 0.020 Gyr** (Planck + BAO, assuming Lambda-CDM). CMB alone: 13.797 +/- 0.023. The error bar is statistical: it holds only if the model does. [source: Planck 2018 VI, https://arxiv.org/abs/1807.06209] (H)

| Time after start | Temperature | Event | Status |
|---|---|---|---|
| ~5.4 x 10^-44 s | ~10^32 K | Planck time: known physics fails | no theory |
| ~10^-36 to 10^-32 s | model-dependent | inflation | widely used, unproven |
| ~10 ps (10^-11 s) | ~160 GeV, 2 x 10^15 K | electroweak crossover: particles gain mass | calculated |
| ~20 microseconds | ~156 MeV, 2 x 10^12 K | quarks confined in protons and neutrons | lattice + colliders |
| ~1 s | ~1 MeV, 10^10 K | neutrinos decouple | strong indirect evidence |
| ~3-20 min | ~10^9 K | helium, deuterium, trace lithium made | tested by abundances |
| 51.7 +/- 0.8 kyr | ~9,300 K | matter overtakes radiation | measured (model) |
| 372.6 +/- 1.0 kyr | ~2,970 K | light released: the CMB | observed |
| to ~100-200 Myr | falling | dark ages, then first stars | stars inferred, not seen |
| 280 Myr | | most distant confirmed galaxy | observed |
| ~630 +/- 60 Myr | | half of hydrogen reionised | measured (model) |
| ~1.1 Gyr | | reionisation complete (z ~ 5.3) | observed |
| 7.66 +/- 0.09 Gyr | | expansion starts to accelerate, ~6.1 Gyr ago | measured (model) |

  [source: PDG 2026 constants, https://pdg.lbl.gov/2026/reviews/rpp2026-rev-astrophysical-constants.pdf ; PDG Big Bang, https://pdg.lbl.gov/2025/reviews/rpp2025-rev-bbang-cosmology.pdf ; PDG nucleosynthesis, https://pdg.lbl.gov/2026/reviews/rpp2026-rev-bbang-nucleosynthesis.pdf ; electroweak, https://arxiv.org/abs/1508.07161 ; QCD, https://arxiv.org/abs/1812.08235 ; Bosman et al. 2022, doi 10.1093/mnras/stac1046] (H. Early times are [calc] from t = 2.42 g^-1/2 T^-2; kelvin values at equality and last scattering are 2.725 K x (1+z).)
- Good line for the page: the oldest moment tested by observation is nucleosynthesis, from about one second on. Everything earlier is extrapolation. [source: PDG nucleosynthesis, above] (H)
- No primordial gravitational waves have been seen (r < 0.036), so inflation stays unconfirmed. [source: PDG 2026 cosmology, https://pdg.lbl.gov/2026/reviews/rpp2026-rev-cosmological-parameters.pdf] (H)
- **Record galaxy: MoM-z14**, redshift 14.44 +/- 0.02, seen as it was 280 Myr after the Big Bang. It replaced JADES-GS-z14-0 (14.18). I found no confirmed z > 15 galaxy by December 2026. [source: Naidu et al. 2026, https://arxiv.org/abs/2505.11263 ; STScI, https://www.stsci.edu/contents/news-releases/2026/news-2026-107] (H; "record" changes fast, recheck before printing)

### Live controversies
- **Hubble tension: unresolved.** Local Distance Network (April 2026): H0 = 73.50 +/- 0.81 km/s/Mpc, 7.1 sigma from the early-Universe value of 67.24 +/- 0.35. Some analyses land between, near 69-71. [source: https://arxiv.org/abs/2510.23823 ; meta-analysis, https://arxiv.org/abs/2601.00650] (H). For readers: if the local value holds and the model must change, the 13.8 Gyr age could change too.
- **Dark energy may be weakening.** DESI DR2 (2025) prefers evolving dark energy at 3.1 sigma with the CMB, and 2.8-4.2 sigma with supernovae. A recalibration of one supernova set cut 4.2 to 3.2. Below the 5-sigma discovery line. [source: https://arxiv.org/abs/2503.14738 ; PDG 2026, https://pdg.lbl.gov/2026/reviews/rpp2026-rev-dark-energy.pdf] (H). Every far-future table (section 6) assumes a constant dark energy.

### Did time begin? No one knows
- **No boundary** (Hartle & Hawking 1983): time becomes space-like near the start, so "before" is like asking what lies south of the South Pole. Challenged mathematically in 2017 by Feldbrugge, Lehners and Turok. [source: doi 10.1103/PhysRevD.28.2960 ; Quanta 2019, https://www.quantamagazine.org/physicists-debate-hawkings-idea-that-the-universe-had-no-beginning-20190606/] (H)
- **Eternal inflation:** our Big Bang is one bubble among many. The **Borde-Guth-Vilenkin theorem** (2003) says that a universe expanding on average is "incomplete" to the past, so inflation alone cannot be past-eternal. It does *not* prove an absolute beginning. [source: https://arxiv.org/abs/gr-qc/0110012] (H)
- **Bounce / cyclic models:** an earlier contraction. Speculative. [GK]
- **Penrose's conformal cyclic cosmology:** the empty far future becomes the next Big Bang. Claimed "Hawking points" in the CMB did not survive independent statistical tests. [source: https://arxiv.org/abs/1808.01740 ; https://arxiv.org/abs/2208.06021] (H)

---

## 3. EARTH'S STORY

### Official boundaries: ICS chart v2026/06, the latest found
[source: https://stratigraphy.org/ICSchart/ChronostratChart2026-06.pdf] (H)

| Unit | Base (Ma) | | Unit | Base (Ma) |
|---|---|---|---|---|
| Hadean Eon | 4,567 | | Permian | 298.9 +/- 0.15 |
| Archean Eon | 4,031 +/- 3 | | **Mesozoic** / Triassic | 251.902 +/- 0.024 |
| Proterozoic Eon | 2,500 | | Jurassic | 201.4 +/- 0.2 |
| - Mesoproterozoic | 1,600 | | Cretaceous | **143.1 +/- 0.6** |
| - Neoproterozoic | 1,000 | | **Cenozoic** / Paleogene | 66.00 |
| - Cryogenian | ~720 | | Eocene | 56.00 |
| - Ediacaran | ~635 | | Oligocene | 33.9 |
| **Phanerozoic** / Cambrian | 538.8 +/- 0.6 | | Neogene / Miocene | 23.04 |
| Ordovician | 486.85 +/- 1.5 | | Pliocene | 5.333 |
| Silurian | 443.1 +/- 0.9 | | Quaternary / Pleistocene | 2.58 |
| Devonian | 419.62 +/- 1.36 | | Holocene | 0.0117 |
| Carboniferous | 358.86 +/- 0.19 | | Meghalayan Age (now) | 0.0042 |

Many books still print older values (Cretaceous 145, Cambrian 541, Archean 4,000).

### Key events

| When | Event | Source, confidence |
|---|---|---|
| 4.567 Ga | first Solar System solids | ICS log (H) |
| ~4.5 Ga (4.43-4.53) | Moon formed by giant impact; a 4.35 Ga "age" may record later remelting | Nimmo et al. 2024, doi 10.1038/s41586-024-08231-0 (H, debated) |
| by ~4.4 Ga | liquid water, inferred from zircon oxygen | Wilde et al. 2001 (M) |
| ~4.2 Ga (4.09-4.33) | LUCA, last universal common ancestor, by molecular clock | Moody et al. 2024, doi 10.1038/s41559-024-02461-1 (M) |
| 4.1 Ga | "potentially biogenic" carbon in a zircon | Bell et al. 2015, doi 10.1073/pnas.1517557112 (L) |
| 3.7 Ga | Isua, Greenland, possible stromatolites | https://en.wikipedia.org/wiki/Earliest_known_life_forms (L, disputed) |
| 3.48 Ga | Dresser stromatolites, Australia: oldest widely accepted life | NHM, https://www.nhm.ac.uk/discover/news/2022/november/oldest-evidence-life-earth-could-help-discover-ancient-life-mars.html (H) |
| ~2.43-2.33 Ga | Great Oxidation begins; permanent only from ~2.22 Ga | Poulton et al. 2021, doi 10.1038/s41586-021-03393-7 (H) |
| ~1.63 Ga | *Qingshania*, multicellular eukaryote | Miao et al. 2024, doi 10.1126/sciadv.adk3208 (H) |
| 717-660 and ~645-635 Ma | Sturtian and Marinoan "Snowball Earth" | Hoffman et al. 2017, doi 10.1126/sciadv.1600983 (H) |
| 558 Ma | *Dickinsonia*: animal confirmed by fossil cholesterol | Bobrovskiy et al. 2018, doi 10.1126/science.aat7228 (H) |
| 518 Ma | Chengjiang fauna: Cambrian explosion in full swing | Yang et al. 2018, https://nora.nerc.ac.uk/id/eprint/521412/ (H) |
| ~470 Ma | land-plant spores (possibly ~480) | https://pmc.ncbi.nlm.nih.gov/articles/PMC3248713/ (M) |
| 390 Ma | oldest known fossil forest, *Calamophyton*, Somerset | Cambridge, https://www.cam.ac.uk/stories/earths-earliest-forest-somerset (H) |
| ~355 Ma | earliest amniote tracks, 35-40 Myr earlier than thought | Long et al. 2025, doi 10.1038/s41586-025-08884-5 (H) |
| ~231 Ma | oldest undisputed dinosaurs | https://pmc.ncbi.nlm.nih.gov/articles/PMC4725541 (H) |
| ~150 Ma | *Archaeopteryx* | [GK] |
| ~135 Ma | first secure flowering-plant pollen (140-133) | https://en.wikipedia.org/wiki/Fossil_history_of_flowering_plants (M) |
| 66.05 Ma | Chicxulub impact | Sprain et al. 2018, doi 10.1130/B31890.1 (H) |
| 56.0 Ma | PETM: +5-8 C, lasting 120-220 kyr | McInerney & Wing 2011, doi 10.1146/annurev-earth-040610-133431 (H) |
| ~50 Ma | India-Asia collision starts raising the Himalaya | USGS, https://pubs.usgs.gov/gip/dynamic/himalaya.html (H, 40-60 debated) |

### The five great extinctions

| Extinction | Date (Ma) | Species lost, Barnosky 2011 |
|---|---|---|
| End-Ordovician | ~443 | 86% |
| Late Devonian | ~372-359, pulses | 75% |
| End-Permian | 251.9 | 96% |
| End-Triassic | ~201 | 80% |
| End-Cretaceous | 66.0 | 76% |

  [source: Barnosky et al. 2011, doi 10.1038/nature09678] (H for citation)
- **Corrective:** Stanley (2016) puts the end-Permian marine loss at about 81%, and the others lower too. Print "roughly 80-96%". [source: doi 10.1073/pnas.1613094113] (H)
- The main end-Permian pulse took 60 +/- 48 kyr. [source: Burgess et al. 2014, doi 10.1073/pnas.1317692111] (H)

### The lengthening day

| When | Day length | Evidence |
|---|---|---|
| 1.4 Ga | 18.7 h; Moon at ~341,000 km | Meyers & Malinverno 2018, doi 10.1073/pnas.1717689115 (H) |
| 2-1 Ga | stuck near 19 h: solar tide balanced lunar tide | Mitchell & Kirscher 2023, doi 10.1038/s41561-023-01202-6 (M) |
| 620 Ma | 21.9 +/- 0.4 h; 400 +/- 7 days, 13.1 months a year | tidal rhythmites, Williams 2000, doi 10.1029/1999RG900016 (H) |
| ~380-400 Ma | ~400 days a year, so ~21.9 h | coral growth lines, Wells 1963, doi 10.1038/197948a0 (M: counts ranged 385-410) |
| Today | 24 h; day lengthens ~1.8 ms per century | https://arxiv.org/abs/2110.09037 (H) |

- **Trap:** 620 Ma and the Devonian give the same day count, which cannot both be exact if slowing was steady. Plot them as error bars, not points.
- The Moon recedes **38.30 +/- 0.09 mm a year**: about 2.2 m since Apollo 11 [calc]. **Trap:** run today's strong tidal friction backwards and the Moon touches Earth only ~1.5 Gyr ago [calc: (2/13) x distance / rate], a third of its true age. Friction was weaker for most of the past, because continents and oceans were arranged differently. [source: https://arxiv.org/abs/2110.09037] (H)
- **Anthropocene:** rejected as a formal epoch in March 2024: 4 for, 12 against, 3 abstentions per the IUGS statement of 20 March 2024 (press counts vary: "12 of 18", "12 of 22"). A 2026 paper in *Earth's Future* argues most votes were invalid under the body's own rules, so the dispute continues. The word stays in wide informal use. [source: IUGS statement, https://www.iugs.org/_files/ugd/f1fc07_40d1a7ed58de458c9f8f24de5e739663.pdf (file link unstable, now 404) ; Max Planck, https://www.mpg.de/27010011/science-or-strategy-researchers-call-for-transparency-over-the-anthropocene-rejection] (H for rejection, M for tally)

---

## 4. THE HUMAN MOMENT

| When | Milestone | Source, confidence |
|---|---|---|
| ~7 Ma | *Sahelanthropus*, Chad. A January 2026 paper argues it walked upright; disputed | Williams et al. 2026, doi 10.1126/sciadv.adv0130 (M) |
| ~6-7 Ma | human and chimpanzee lines part (estimates 5.5-9) | https://en.wikipedia.org/wiki/Chimpanzee%E2%80%93human_last_common_ancestor (M) |
| 3.66 Ma | Laetoli footprints | https://australian.museum/learn/science/human-evolution/australopithecus-afarensis/ (H) |
| 3.3 Ma | oldest stone tools, Lomekwi 3, Kenya | Harmand et al. 2015, doi 10.1038/nature14464 (H, some doubt context) |
| ~3.2 Ma | Lucy | NHM, https://nhm.ac.uk/discover/australopithecus-afarensis-lucy-species.html (H) |
| 2.8 Ma | oldest *Homo*, Ledi-Geraru | Villmoare et al. 2015, doi 10.1126/science.aaa1343 (H) |
| ~2.0 Ma | *Homo erectus*, Drimolen | Herries et al. 2020, doi 10.1126/science.aaw7293 (H) |
| ~1.85 Ma | hominins in Georgia, Dmanisi | [GK] |
| 1.5 Ma | bone-tool workshop, Olduvai | https://www.ucl.ac.uk/social-historical-sciences/news/2025/mar/prehistoric-bone-tool-factory-15-million-years-ago-revealed (H) |
| ~1 Ma | fire *used*, Wonderwerk Cave | Berna et al. 2012, doi 10.1073/pnas.1117620109 (H) |
| 773 +/- 4 ka | Casablanca hominins near the root of our lineage | Hublin et al. 2026, doi 10.1038/s41586-025-09914-y (M) |
| 476 +/- 23 ka | interlocking wooden structure, Kalambo Falls | Barham et al. 2023, doi 10.1038/s41586-023-06557-9 (H) |
| **~400 ka** | **fire *made* on demand, Barnham, Suffolk**: 350 kyr earlier than previous evidence | Davis et al. 2025, doi 10.1038/s41586-025-09855-6 (H) |
| ~300-315 ka | oldest *Homo sapiens*, Jebel Irhoud | Hublin et al. 2017, doi 10.1038/nature22336 (H) |
| **>= 67.8 ka** | **oldest dated rock art: hand stencil, Muna, Sulawesi** | Oktaviana et al. 2026, doi 10.1038/s41586-025-09968-y (H, minimum age) |
| ~65 or <50 ka | people reach Australia: archaeology and genetics disagree | Clarkson et al. 2017, doi 10.1038/nature22968 (contested) |
| >= 51.2 ka | oldest figurative scene, Sulawesi | Oktaviana et al. 2024, doi 10.1038/s41586-024-07541-7 (H) |
| 50.5-43.5 ka | Neanderthal genes enter our line | Iasi et al. 2024, doi 10.1126/science.adq3010 (H) |
| ~40 ka | Neanderthals vanish from Europe (41-39) | Higham et al. 2014, doi 10.1038/nature13621 (H) |
| 23-21 ka | White Sands footprints, New Mexico | https://news.arizona.edu/news/earliest-evidence-humans-americas-confirmed-new-u-study (H, once disputed) |
| ~11.5 ka | Gobekli Tepe, built c. 9500 BC | DAI, https://www.dainst.blog/the-tepe-telegrams/2016/06/22/how-old-ist-it-dating-gobekli-tepe/ (H) |
| 11-10 ka | farming, domestic crops clear by ~10.5 ka | Weiss & Zohary 2011, doi 10.1086/658367 (H) |
| ~3350-3200 BC | writing, Uruk | https://cdli.ox.ac.uk/wiki/proto-cuneiform (H) |

- **Brain volume (cm3):** *A. afarensis* ~400-450; *H. habilis* ~510-600; *H. erectus* ~550-1,250; *H. naledi* 465-610, yet it lived only ~335-236 ka [GK]; modern average ~1,130 (women) to 1,270 (men), with 1,350 often quoted. Largest Neanderthal (Amud 1): 1,736. No straight ladder upwards. [source: https://australian.museum/learn/science/human-evolution/larger-brains/ ; https://en.wikipedia.org/wiki/Brain_size ; https://en.wikipedia.org/wiki/Neanderthal] (M)
- **Humans ever born: ~117 billion** (PRB, Nov 2022, still the latest found), of whom ~7% are alive now. By 1 CE 55 billion had already been born. It is a model, starting from 190,000 BC. [source: PRB, https://www.prb.org/articles/how-many-people-have-ever-lived-on-earth/] (H as citation, M as fact)
- **Generation length:** 26.9 years averaged over 250,000 years. [source: Wang et al. 2023, doi 10.1126/sciadv.abm7047] (H)

**Generations ago** [calc, at 26.9 yr]: Moon landing 2; Siccar Point 9; Columbus 20; 1 CE 75; Great Pyramid 170; first writing 198; first farms ~400; Muna hand stencil 2,520; Jebel Irhoud ~11,700. Spread idea: all the generations since writing would fit in one lecture theatre.

### Cosmic calendar: 13.787 billion years in one 365-day year
Popularised by Sagan, *The Dragons of Eden* (1977). [source: https://en.wikipedia.org/wiki/The_Dragons_of_Eden]
**Formula:** seconds before midnight on 31 December = (years ago / 13.787 x 10^9) x 31,536,000.
**Scale:** 1 month = 1.15 Gyr; 1 day = 37.8 Myr; 1 hour = 1.57 Myr; 1 minute = 26,230 yr; 1 second = 437 yr. All rows [calc] from dates above. To plot, round to the certainty of the date.

| Calendar | Event | | Calendar | Event |
|---|---|---|---|---|
| 1 Jan 00:00 | Big Bang | | 28 Dec 00:42 | *Stegosaurus* (150 Ma) |
| 1 Jan 00:14 | CMB released | | 30 Dec 06:02 | Chicxulub |
| ~4 Jan | first stars (150 Myr assumed) | | 30 Dec 12:25 | PETM |
| 8 Jan | light leaves MoM-z14 | | 31 Dec 19:33 | *Sahelanthropus* |
| 17 Jan | Universe half reionised | | 31 Dec 21:54 | first stone tools |
| 22 Jul | expansion accelerates | | 31 Dec 21:58 | Lucy |
| 2 Sep | Solar System | | 31 Dec 22:44 | *Homo erectus* |
| 3 Sep | Moon (4.51 Ga assumed) | | 31 Dec 23:44:45 | fire-making |
| 6 Sep | oldest zircon | | 31 Dec 23:47:59 | *Homo sapiens* (315 ka) |
| 11 Sep | LUCA | | 31 Dec 23:57:25 | hand stencil, Muna |
| 30 Sep | oldest accepted fossils | | 31 Dec 23:58:28 | Neanderthals vanish |
| 28 Oct | oxygen rises (2.43 Ga) | | 31 Dec 23:59:33 | Holocene; Gobekli Tepe |
| 18 Nov | multicellular eukaryotes | | 31 Dec 23:59:48 | writing |
| 13 Dec | Snowball Earth | | 31 Dec 23:59:49.5 | Great Pyramid |
| 17 Dec 05:27 | *Dickinsonia* | | 31 Dec 23:59:55.3 | Cleopatra dies |
| 17 Dec 17:39 | Cambrian begins | | 31 Dec 23:59:58.8 | Columbus sails |
| 21 Dec | first forests | | 31 Dec 23:59:59.46 | Siccar Point, 1788 |
| 22 Dec | first amniote tracks | | 31 Dec 23:59:59.87 | Moon landing |
| 25 Dec 07:55 | end-Permian extinction | | last 0.18 s | an 80-year life |

---

## 5. THE SCALE OF DURATIONS

About one item per power of ten where nature offers one. "log" = log10 of seconds. Year-based values converted by [calc].

| log | Seconds | What | Source, confidence |
|---|---|---|---|
| -43.3 | 5.39e-44 | Planck time | NIST, https://physics.nist.gov/cgi-bin/cuu/Value?plkt (H) |
| -24.6 | 2.6e-25 | life of a Z boson (W: 3.1e-25) | hbar/width, PDG 2026, https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf (H) |
| -24.3 | 4.6e-25 | life of a top quark | hbar/width, PDG 2026 (H) |
| -23.3 | 5.6e-24 | light crosses a proton | [calc], radius 0.84 fm |
| -21.7 | ~2e-22 | life of a Higgs boson | hbar/width, PDG 2026 (M, indirect) |
| -18.6 | 2.47e-19 | light crosses a hydrogen molecule: shortest interval directly timed | Grundmann et al. 2020, doi 10.1126/science.abb9318 (H) |
| -16.7 | 1.92e-17 | **shortest light pulse, 19.2 attoseconds** | Ardana-Lamas et al. 2025, doi 10.34133/ultrafastscience.0128 (H) |
| -16.1 | 8.4e-17 | life of a neutral pion | PDG (H) |
| -15.8 | 1.5e-16 | electron's Bohr orbit in hydrogen | [calc] |
| -14.7 | 1.8e-15 | one wave of green light | [calc] |
| -14.2 | 6.4e-15 | one frame of the fastest camera, 156.3 trillion fps | INRS, https://inrs.ca/en/news/pushing-back-the-limits-of-optical-imaging-by-processing-trillions-of-frames-per-second/ (H) |
| -12.7 | 2.0e-13 | first step of seeing: retinal changes shape | Schoenlein et al. 1991, doi 10.1126/science.1925597 (H) |
| -12.5 | 2.9e-13 | life of a tau lepton | PDG, https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf (H) |
| -11.5 | 3e-12 | photosynthesis separates its first charge | https://pmc.ncbi.nlm.nih.gov/articles/PMC322989 (H) |
| -10.0 | 1.09e-10 | one caesium tick; 9,192,631,770 make a second | SI definition (H) |
| -9.0 | 1.0e-9 | light travels 30 cm | [calc] |
| -7.6 | 2.60e-8 | life of a charged pion | PDG (H) |
| -5.7 | 2.20e-6 | life of a muon | PDG (H) |
| -4.7 | ~2e-5 | age of Universe when protons formed | section 2 |
| -2.8 | 1-2e-3 | nerve impulse | https://elifesciences.org/reviewed-preprints/106995 (M) |
| -0.7 | 0.1-0.4 | blink of an eye | BioNumbers, https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100706 (H) |
| -0.1 | ~0.8-1 | heartbeat at rest | [GK] |
| 0.1 | 1.28 | light from the Moon | [calc] |
| 2.5 | <300 | adult life of female mayfly *Dolania* | https://en.wikipedia.org/wiki/Dolania, after Sweeney & Vannote 1982 (M) |
| 2.7 | 499 | light from the Sun | [calc] |
| 2.9 | 878 | mean life of a free neutron | PDG, https://pdg.lbl.gov/2026/tables/rpp2026-sum-baryons.pdf (H, methods disagree by ~9 s) |
| 4.9 | 86,400 | a day | |
| 5.5 | ~3e5 | life of a gut-lining cell, 3-5 days | Sender & Milo 2021, doi 10.1038/s41591-020-01182-9 (H) |
| 6.4 | 2.55e6 | new Moon to new Moon | [calc] |
| 7.0 | 1.0e7 | life of a red blood cell, ~120 days | Sender & Milo 2021 (H) |
| 7.5 | 3.16e7 | a year | |
| 8.5 | ~3e8 | one drop of the Queensland pitch experiment, 8-13 yr | UQ, https://news.uq.edu.au/2014-11-10-explainer-pitch-drop-experiment (H) |
| 8.5 | ~3e8 | ~10% of fat cells replaced each year | Spalding et al. 2008, doi 10.1038/nature06902 (H) |
| 8.9 | 8.5e8 | a human generation | section 4 |
| 9.0 | 1.0e9 | a billion seconds = 31.7 years | [calc] |
| 9.4 | 2.3e9 | world life expectancy, 73.3 yr | UN 2024, https://www.un.org/en/global-issues/population (H) |
| 10.1 | 1.2e10 | Greenland shark, 392 +/- 120 yr | Nielsen et al. 2016, doi 10.1126/science.aaf1703 (H) |
| 10.2 | 1.6e10 | ocean quahog clam, 507 yr | [GK] |
| 11.2 | 1.5e11 | Methuselah, bristlecone pine, ~4,850 yr | Smithsonian, https://www.smithsonianmag.com/science-nature/the-science-behind-the-oldest-trees-on-earth-180981372/ (H) |
| 11.3 | 1.8e11 | carbon-14 half-life | section 1 |
| 11.9 | 8.1e11 | one wobble of Earth's axis, ~25,800 yr | [GK] |
| 13.0 | 1e13 | *Homo sapiens* so far | section 4 |
| 14.0 | 1.0e14 | since the first stone tools | section 4 |
| 15.3 | 2.1e15 | since the last big dinosaurs | section 3 |
| 15.9 | 7e15 | Sun's orbit of the Galaxy, 225-250 Myr | EarthSky, https://earthsky.org/astronomy-essentials/milky-way-rotation/ (M) |
| 16.3 | 2.2e16 | uranium-235 half-life | section 1 |
| 17.2 | 1.4e17 | age of Earth | section 1 |
| 17.4 | 2.4e17 | until the Sun peaks as a red giant | section 6 |
| 17.6 | 4.35e17 | **age of the Universe** | section 2 |
| 18.2 | 1.6e18 | rubidium-87 half-life | section 1 |
| 20.6 | 4e20 | smallest stars burn out, ~10^13 yr | section 6 |
| 21.5 | 3e21 | star formation ends, ~10^14 yr | section 6 |
| 26.5 | 3e26 | galaxies evaporate, ~10^19 yr | section 6 |
| 29.5 | 3.5e29 | xenon-124 half-life, 1.1e22 yr: rarest decay seen directly | XENON 2022, https://arxiv.org/abs/2205.04158 (H) |
| 31.9 | 7e31 | tellurium-128 half-life, 2.2e24 yr: longest known, geochemical | https://en.wikipedia.org/wiki/Isotopes_of_tellurium (M) |
| >41.9 | >7.6e41 | proton: no decay seen, >2.4e34 yr (to positron + pion) | Super-K 2020, doi 10.1103/PhysRevD.102.112011 (H) |
| 74.8 | 6.6e74 | black hole of one solar mass evaporates, 2.1e67 yr | [calc] |
| 85.5 | 3e85 | white dwarfs evaporate? ~10^78 yr | Falcke 2025 (L) |
| 94.7 | 5e94 | the Milky Way's central black hole evaporates, 1.7e87 yr | [calc] |
| 107.8 | 7e107 | a black hole of 10^11 Suns, about the largest expected, 2e100 yr | [calc] |

- Black-hole formula: t = 5120 pi G^2 M^3 / (hbar c^4) = 2.1 x 10^67 yr x (M/Msun)^3. It ignores infalling light and matter, and extra particle species. [calc]
- **Two facts for the spread:** the age of the Universe is ~8 x 10^60 Planck times. And the ladder has empty rungs: nothing has been observed between 10^-43 and 10^-25 s.
- There are more attoseconds in one second (10^18) than seconds since the Big Bang (4.35 x 10^17). [calc] (H)
- An 80-year life is 2.5 billion seconds and, at 70 beats a minute, about 2.9 billion heartbeats. [calc]
- About 330 billion of your cells are replaced each day, but heart muscle renews at only ~1% a year at 25, falling to 0.45% by 75. [source: Sender & Milo 2021 ; Bergmann et al. 2009, doi 10.1126/science.1164680] (H)

---

## 6. THE FAR FUTURE

| From now | Event | Source, confidence |
|---|---|---|
| ~100-300 Myr | Saturn's rings gone | NASA, https://science.nasa.gov/missions/cassini/nasa-research-reveals-saturn-is-losing-its-rings-at-worst-case-scenario-rate/ (M) |
| ~250 Myr | next supercontinent (Pangaea Ultima, also "Proxima"); only 8-25% of land fit for mammals, against 66% today | Farnsworth et al. 2023, doi 10.1038/s41561-023-01259-3 (M, model) |
| ~600 Myr (to 1.2 Gyr) | last total solar eclipse | https://www.space.com/37627-total-solar-eclipse-earth-moon-alignment-future.html (M) |
| 1.08 +/- 0.14 Gyr | oxygen collapses: Earth's breathable air is a phase | Ozaki & Reinhard 2021, doi 10.1038/s41561-021-00693-5 (M, model) |
| 1.6-1.86 Gyr | last land plants (older estimates: under 1 Gyr) | Graham et al. 2024, doi 10.3847/PSJ/ad7856 (M, model) |
| >= 1.5 Gyr | oceans may survive this long | NASA, https://astrobiology.nasa.gov/news/under-the-bright-lights-of-an-aging-sun/ (M) |
| 0-10 Gyr | Milky Way and Andromeda: **only ~50% chance of merging within 10 Gyr**; ~2% for a head-on hit in 4-5 Gyr | Sawala et al. 2025, doi 10.1038/s41550-025-02563-1 (H) |
| 7.59 Gyr | Sun's red-giant peak; Earth probably swallowed | Schroder & Smith 2008, doi 10.1111/j.1365-2966.2008.13022.x (M: depends on mass loss) |
| ~100 Gyr | other galaxy groups out of sight: evidence of the Big Bang disappears | Krauss & Scherrer 2007, https://arxiv.org/abs/0704.0221 (M) |
| ~10^13 yr | smallest stars (0.08 Suns) die: ~12 trillion yr | Adams et al. 2004, https://ui.adsabs.harvard.edu/abs/2004RMxAC..22...46A/abstract (H, model) |
| ~10^14 yr | last star formation: end of Stelliferous Era | Adams & Laughlin 1997 (H, model) |
| 10^15-10^37 yr | Degenerate Era: white dwarfs, neutron stars, brown dwarfs. Galaxies evaporate ~10^19 | same |
| ~10^37 yr | protons decay, *if* they do | same (speculative) |
| 10^38-10^100 yr | Black Hole Era | same |
| >10^100 yr | Dark Era: thin, cooling particles; heat death | same |

  [source: Adams & Laughlin 1997, https://arxiv.org/abs/astro-ph/9701131]
- **Falcke, Wondrak & van Suijlekom (2025):** if all dense objects evaporate by a Hawking-like process, white dwarfs last at most ~10^78 years (popularly "the Universe ends sooner"; earlier figure 10^1100), neutron stars ~10^68, the Moon ~10^89-10^90. The underlying effect is disputed and untested: call it a proposal. [source: https://arxiv.org/abs/2410.14734 ; Radboud, https://www.ru.nl/en/research/research-news/universe-decays-faster-than-thought-but-still-takes-a-long-time] (L)
- **Vacuum decay:** if our vacuum is only metastable, a bubble could rewrite physics. Central estimate 10^139 years; more than 10^58 at 95% confidence. New physics could change it entirely. [source: Andreassen et al. 2018, https://arxiv.org/abs/1707.08124] (L)
- **Perspective:** we live 0.014% of the way through the age of stars (13.8 Gyr of 10^14 yr). Squeeze everything so far into one second, and the last black holes go some 2 x 10^82 *years* later. [calc]

---

## 7. SURPRISING COMPARISONS, CHECKED

1. ***T. rex* lived closer to us than to *Stegosaurus*.** 150 to 68 Ma = 82 Myr; 66 Ma to now. [source: https://www.smithsonianmag.com/science-nature/on-dinosaur-time-65556840/] (H)
2. **Cleopatra died closer to the Moon landing than to the building of the Great Pyramid.** ~2,530 yr after c. 2560 BC; 1,998 yr before 1969. [source: https://aeraweb.org/how-old-are-the-pyramids/] (H)
3. **Mammoths outlived the building of the Great Pyramid** by ~500 years, on Wrangel Island until ~4,000 yr ago. [source: https://www.sciencenews.org/article/last-woolly-mammoths-species-extinct] (H)
4. **Sharks are older than trees**: undisputed shark fossils ~420 Ma, trees ~390 Ma. The popular "450" rests on disputed scales. [source: https://www.livescience.com/animals/sharks/are-sharks-really-older-than-trees] (M)
5. **Teaching at Oxford (1096) predates the Aztec capital Tenochtitlan (1325)** by 229 years. [source: https://www.smithsonianmag.com/smart-news/oxford-university-is-older-than-the-aztecs-1529607/] (H)
6. **Stone tools are over ten times older than our species**: 3.3 Ma against ~0.3 Ma. (H)
7. **88% of Earth's history came before the Cambrian.** (4,567 - 538.8) / 4,567. [calc] (H)
8. **One Snowball Earth lasted ~57 Myr**, 86% of the time since the dinosaurs died. [calc] (H)
9. **Saturn's rings may be younger than the first sharks**: 100-400 Myr. **Contested**: a 2024 study allows 4.5 Gyr. Always print "may". [source: Kempf et al. 2023, doi 10.1126/sciadv.adf8537 ; Hyodo et al. 2024, doi 10.1038/s41561-024-01598-9] (M)
10. **Arms spread wide (1.8 m) = Earth's age**: the Cambrian starts 21 cm from one fingertip, the dinosaurs die at 2.6 cm, *Homo sapiens* is 0.12 mm, writing 2 thousandths of a millimetre. [calc] (H)

---

## 8. QUOTATIONS, CHECKED

- **Hutton**, 1788: "The result, therefore, of our present enquiry is, that we find no vestige of a beginning,--no prospect of an end." *Theory of the Earth*, Trans. RSE I, p. 304. [source: https://web.viu.ca/johnstoi/essays/hutton.htm] (H)
- **Playfair** on Siccar Point: "The mind seemed to grow giddy by looking so far into the abyss of time; and while we listened with earnestness and admiration to the philosopher who was now unfolding to us the order and series of these wonderful events, we became sensible how much farther reason may sometimes go than imagination can venture to follow." Trans. RSE V (1805), p. 73. [source: 1822 *Works*, vol. IV, https://archive.org/details/worksjohnplayfa03playgoog ; https://par.nsf.gov/servlets/purl/10603949] (H)
- **Darwin**, *Origin*, 1859, p. 481: "The mind cannot possibly grasp the full meaning of the term of a hundred million years; it cannot add up and perceive the full effects of many slight variations, accumulated during an almost infinite number of generations." [source: variorum, above] (H)
- **Lyell**, 1830: "The imagination was first fatigued and overpowered by endeavouring to conceive the immensity of time required for the annihilation of whole continents by so insensible a process." [source: https://susanwisebauer.com/charles-lyell-principles-of-geology-1830/] (H)
- **Holmes**, 1913: "It is perhaps a little indelicate to ask of our Mother Earth her age, but Science acknowledges no shame and from time to time has boldly attempted to wrest from her a secret which is proverbially well guarded." [source: https://gutenberg.org/ebooks/78241] (H)
- **Rutherford**, recalling 1904: "To my relief, Kelvin fell fast asleep, but as I came to the important point, I saw the old bird sit up, open an eye and cock a baleful glance at me! ... Behold! the old boy beamed upon me." In Eve 1939, p. 107. [source: above] (H)
- **Twain**, "Was the World Made for Man?" (written 1903): "If the Eiffel tower were now representing the world's age, the skin of paint on the pinnacle-knob at its summit would represent man's share of that age; and anybody would perceive that that skin was what the tower was built for. I reckon they would, I dunno." [source: https://todayinsci.com/T/Twain_Mark/WasTheWorldMadeForMan.htm] (H). True scale: on a 330 m tower our species is ~23 mm, writing 0.4 mm. [calc]
- **McPhee**, *Basin and Range* (1981): "in a single stroke with a medium-grained nail file you could eradicate human history." [source: https://dangerblog.blogspot.com/2003/12/world-history-following-is-from-john.html] (M: check against the book; in copyright, keep it short)

---

## MYTHS & TRAPS

1. **"Ussher said 9 a.m."** No: he said nightfall. The 9 a.m. is John Lightfoot's (1644). Nor did he write "4004 BC" himself.
2. **"The mind grew giddy."** Playfair wrote "*seemed to grow* giddy", 17 years after the trip.
3. **"Radioactivity proved Kelvin wrong."** It gave the clock, but his key error was a rigid, conducting Earth. Perry saw this in 1895.
4. **"Darwin claimed 300 million years."** Yes, for the Weald alone, and only until 1861.
5. **The king's nose and the nail file** is Stephen Jay Gould's paraphrase of McPhee (*Time's Arrow, Time's Cycle*, 1987), not McPhee's wording. McPhee used outstretched arms.
6. **Buffon, "time is the great workman of nature":** no primary source found. Do not print.
7. **"43 attoseconds is the shortest pulse."** Superseded in 2025 by 19.2.
8. **"Oldest art is 45,500 or 51,200 years."** The oldest is now a stencil of at least 67,800.
9. **"The Big Bang was an explosion at a point."** It was expansion everywhere. We do not know that it was the beginning of time.
10. **"Andromeda will hit us in 4 billion years."** Now about a coin toss within 10 billion.
11. **"The Sun swallows Earth in 5 billion years."** About 5 Gyr is when it leaves the main sequence [GK]; the giant peak is 7.6. Life ends far sooner.
12. **"The Anthropocene is our epoch."** Officially we live in the Holocene, Meghalayan Age.
13. **"Xe-124 half-life 1.8 x 10^22 years"** is the 2019 value; revised to 1.1 x 10^22 in 2022.
14. **"Half of everyone who ever lived is alive now."** It is about 7%.
15. **Radiocarbon cannot date dinosaurs:** after ~50,000 years too little is left.
16. **"Half-life = lifetime."** Particle "lives" in section 5 are *mean* lives: half-life = 0.693 x mean life.
17. **"In 10^14 years X will happen."** Far-future dates are model outputs, not forecasts. Suggest a visual code: observed / calculated / speculative.

---

## GAPS (not verified)
- Buffon's 74,832 in the original French; items marked [GK]; the McPhee line against a printed copy.
- Beyond EPICA final chronology: likely to appear after this dossier.
- EGU 2026 ice-core abstracts were seen only as search extracts (the site was offline).

---

## SOURCES
**History of deep time**
- Barnosky A. et al. "Has the Earth's sixth mass extinction already arrived?" *Nature* 2011. doi 10.1038/nature09678
- Darwin C. *On the Origin of Species*, 1859-72, variorum. https://darwin-online.org.uk
- England P., Molnar P., Richter F. "John Perry's neglected critique of Kelvin's age for the Earth." *GSA Today* 2007. https://www.geosociety.org/gsatoday/archive/17/1/pdf/i1052-5173-17-1-4.pdf
- Eve A. S. *Rutherford*, 1939. https://archive.org/details/in.ernet.dli.2015.80800
- Holmes A. *The Age of the Earth*, 1913. https://gutenberg.org/ebooks/78241
- Hutton J. "Theory of the Earth." *Trans. RSE* I, 1788. https://web.viu.ca/johnstoi/essays/hutton.htm
- Kelvin (W. Thomson). "On the Secular Cooling of the Earth", 1862. https://zapatopi.net/kelvin/papers/on_the_secular_cooling_of_the_earth.html
- Patterson C. "Age of meteorites and the earth." *Geochim. Cosmochim. Acta* 1956. doi 10.1016/0016-7037(56)90036-9
- Playfair J. *Works*, vol. IV, 1822. https://archive.org/details/worksjohnplayfa03playgoog

**Clocks**
- Bronk Ramsey C. et al. *Science* 2012. doi 10.1126/science.1226660
- Friedrich M. et al. *Radiocarbon* 2004. https://www.cambridge.org/core/product/41104F23F7389472787A965C7AD6D702
- Reimer P. et al. "IntCal20." *Radiocarbon* 2020. doi 10.1017/RDC.2020.41
- Shackleton S. et al. "Miocene and Pliocene ice and air from the Allan Hills." *PNAS* 2025. doi 10.1073/pnas.2502681122
- USGS. "Radiometric Time Scale." https://pubs.usgs.gov/gip/geotime/radiometric.html
- Valley J. et al. *Nature Geoscience* 2014. doi 10.1038/ngeo2075 ; Wilde S. et al. *Nature* 2001. doi 10.1038/35051550
- Villa I. et al. 2015, doi 10.1016/j.gca.2015.05.025 ; 2022, doi 10.1515/pac-2021-1202

**Cosmos and future**
- Adams F., Laughlin G. "A dying universe." *Rev. Mod. Phys.* 1997. doi 10.1103/RevModPhys.69.337
- Andreassen A. et al. *Phys. Rev. D* 2018. doi 10.1103/PhysRevD.97.056006
- Borde A., Guth A., Vilenkin A. "Inflationary Spacetimes Are Incomplete in Past Directions." *PRL* 2003. doi 10.1103/PhysRevLett.90.151301
- DESI Collaboration. DR2 results, 2025. https://arxiv.org/abs/2503.14738
- Falcke H., Wondrak M., van Suijlekom W. *JCAP* 2025. doi 10.1088/1475-7516/2025/05/023
- Hartle J., Hawking S. "Wave function of the Universe." *Phys. Rev. D* 1983. doi 10.1103/PhysRevD.28.2960
- Krauss L., Scherrer R. *Gen. Rel. Grav.* 2007. doi 10.1007/s10714-007-0472-9
- Local Distance Network, *A&A* 2026. https://arxiv.org/abs/2510.23823
- Naidu R. et al. "A Cosmic Miracle." *Open J. Astrophysics* 2026. doi 10.33232/001c.156033
- Particle Data Group. *Review of Particle Physics*, 2026. https://pdg.lbl.gov
- Planck Collaboration. "Planck 2018 results VI." https://arxiv.org/abs/1807.06209
- Sawala T. et al. "No certainty of a Milky Way-Andromeda collision." *Nature Astronomy* 2025. doi 10.1038/s41550-025-02563-1
- Schroder K.-P., Smith R. *MNRAS* 2008. doi 10.1111/j.1365-2966.2008.13022.x

**Earth and life**
- International Commission on Stratigraphy. Chart v2026/06. https://stratigraphy.org/chart
- Burgess S. et al. *PNAS* 2014. doi 10.1073/pnas.1317692111 ; Stanley S. *PNAS* 2016. doi 10.1073/pnas.1613094113
- Farnsworth A. et al. *Nature Geoscience* 2023. doi 10.1038/s41561-023-01259-3 ; Ozaki K., Reinhard C. *Nature Geoscience* 2021. doi 10.1038/s41561-021-00693-5
- Meyers S., Malinverno A. *PNAS* 2018. doi 10.1073/pnas.1717689115 ; Williams G. *Rev. Geophysics* 2000. doi 10.1029/1999RG900016 ; Wells J. *Nature* 1963. doi 10.1038/197948a0
- Moody E. et al. *Nature Ecology & Evolution* 2024. doi 10.1038/s41559-024-02461-1

**Humans**
- Davis R. et al. "Earliest evidence of making fire." *Nature* 2025. doi 10.1038/s41586-025-09855-6
- Hublin J.-J. et al. *Nature* 2017. doi 10.1038/nature22336 ; *Nature* 2026. doi 10.1038/s41586-025-09914-y
- Oktaviana A. et al. "Rock art from at least 67,800 years ago in Sulawesi." *Nature* 2026. doi 10.1038/s41586-025-09968-y
- Kaneda T., Haub C. (PRB). "How Many People Have Ever Lived on Earth?" 2022. https://www.prb.org/articles/how-many-people-have-ever-lived-on-earth/
- Wang R. et al. "Human generation times across the past 250,000 years." *Science Advances* 2023. doi 10.1126/sciadv.abm7047

All other links are given in full on the fact line that uses them.
