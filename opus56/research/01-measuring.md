# 01 · HOW HUMANS MEASURED TIME: from the sky to the atom

Fact dossier, compiled 28 Dec 2026. Confidence tags: (high) authoritative source, no conflict found; (med) secondary source, or sources differ slightly; (low) contested or unconfirmed. **How it was read:** quotations, the BIPM resolutions, the 1884 protocols, IERS data and arXiv abstracts were opened directly; many other pages were read only through a search tool's summary, so open the cited page before printing an exact figure. **[own calc]** = computed for this dossier from the source named. **[background]** = standard knowledge not re-checked in this session; verify before printing it as a hard fact.

## 0. HEADLINES THAT DATE OLDER BOOKS (all from 2024-26)

- **Leap seconds are abolished from 20 May 2027**, not 2035. The 28th CGPM (Versailles, 13-15 Oct 2026) adopted Resolution 5 on 15 Oct 2026: "continuous UTC will become effective on 20 May 2027", and the maximum |UT1-UTC| becomes 3,600 s (1 hour) (high) [source: BIPM, CGPM 2026 Res. 5, https://www.bipm.org/en/cgpm-2026/resolution-5]
- **The first working nuclear clocks exist.** Two teams (PTB/TU Wien and Tsinghua) published thorium-229 clocks in *Nature*, reported 7 Oct 2026. They are prototypes, far from the best atomic clocks (high) [source: Physics World, https://physicsworld.com/a/nuclear-clocks-finally-see-the-light/]
- **New accuracy record:** a lutetium-ion clock in Singapore, uncertainty about 1 × 10⁻¹⁹ (*Nature*, 23 Sep 2026). It overtook NIST's aluminium-ion clock (5.5 × 10⁻¹⁹, July 2025) and a Chinese calcium-ion clock (4.4 × 10⁻¹⁹, PRL, announced March 2026) (high; peer-reviewed, I found no independent replication yet) [source: NUS/CQT release, https://www.eurekalert.org/news-releases/1144977]
- **The Earth has slowed again.** 2020-25 days averaged slightly under 24 h; 2026 days averaged about 0.53 ms *over* 24 h (see §6) (med-high, own calc) [source: IERS finals data, https://datacenter.iers.org/data/latestVersion/finals.all.iau2000.txt]

## 1. SKY CYCLES

**Lengths (print these)**
- Mean solar day: 86,400 s by convention. IERS says the real one currently exceeds this by roughly 0.2 ms after removing seasonal effects (value drifts) (high) [source: IERS constants, https://hpiers.obspm.fr/eop-pc/models/constants.html]
- Sidereal day: 86,164.0905 s = 23 h 56 min 4.09 s (high) [source: IERS constants, same URL]
- Rotation relative to distant stars ("stellar day"): 86,164.0989 s, 8 ms longer because of precession (high) [source: IERS via Wikipedia "Earth's rotation", https://en.wikipedia.org/wiki/Earth%27s_rotation]
- Mean synodic month (new moon to new moon): 29.530589 days = 29 d 12 h 44 min 3 s (high) [source: Chapront-Touzé & Chapront 1988 via Wikipedia "Lunar month", https://en.wikipedia.org/wiki/Lunar_month]
- Mean tropical year: 365.242190402 d = 365 d 5 h 48 min 45.25 s. Sidereal year: 365.256363 d (high) [source: IERS constants, same URL]
- 12 lunations = 354.37 d, about 10.9 d short of the solar year: the root problem of every calendar [own calc]
- The day lengthens about 1.8 ms per century (eclipse records 720 BC to AD 2015); tides alone would give +2.3 (high) [source: Stephenson, Morrison & Hohenkerk 2016, https://pmc.ncbi.nlm.nih.gov/articles/PMC5247521/]

**Equation of time (sundial minus clock), 2027 at Greenwich** [own calc, Skyfield/JPL DE421] (high)
- Sundial most ahead: +16 min 27 s on 3 Nov. Most behind: -14 min 12 s on 11 Feb. Zero crossings near 15 Apr, 12-13 Jun, 1 Sep, 25 Dec.
- Longest noon-to-noon day: 24 h + 29.9 s (around 22-23 Dec). Shortest: 24 h - 21.5 s (mid-September). Causes: elliptical orbit and tilted axis.

**Why 24, 60, 60**
- 24: Egyptian astronomers marked night hours by stars ("decans"). In the New Kingdom, 12 star-marked divisions of night plus 12 of daylight gave a 24-part day. Why twelve is not known for certain (med) [source: Lombardi, Scientific American 2007, https://www.scientificamerican.com/article/experts-time-division-days-hours-minutes]
- 60: Babylonian astronomy used base 60 inherited from the Sumerians. Ptolemy (c. AD 150) divided degrees into *partes minutae primae* ("first small parts", minutes) and *partes minutae secundae* (seconds). These were parts of an ANGLE long before they were parts of an hour (high) [source: Lombardi, same URL]
- Minutes meant little to the public until clocks displayed them, near the end of the 16th century (med) [source: Lombardi, same URL]
- Equal ("equinoctial") hours were proposed by Hipparchus (2nd c. BC), but most people used unequal hours for many centuries more (high) [source: Lombardi, same URL]
- Unequal hours: daylight always split in 12. At Rome's latitude a daytime "hour" ran from 46 min (December) to 76 min (June); at London's, 39 to 83 min; at Luxor's, 53 to 69 min [own calc, modern sky] (high)

**The seven-day week**
- Derivation of the day order (good diagram). Rank the seven "planets" by apparent slowness: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon. Give each hour a ruler in that order. 24 = 3 × 7 + 3, so each new day starts three places on: Saturn, Sun, Moon, Mars, Mercury, Jupiter, Venus = Saturday to Friday. Ancient sources: Vettius Valens 1.10; Dio Cassius 37.18-19 (high) [source: Bultrighini, UCL, https://discovery.ucl.ac.uk/id/eprint/10115451/]
- CORRECTIVE: the planetary week is usually credited to Hellenistic Egypt or Babylon. Bultrighini and Stern find no trace of it there; the earliest evidence is Italian, second half of the 1st c. BC, and it includes a Pompeii graffito (before AD 79) listing the "days of the gods". The "Chaldean" order itself is not attested before the 2nd c. BC (med-high; a revisionist but well-argued position) [source: Bultrighini, same URL]
- The Jewish sabbath week is a separate, older seven-day cycle; the two merged under Rome [background]
- Attempt to kill the week: the USSR ran staggered five-day work weeks from autumn 1929, then six-day weeks from Dec 1931, and restored the seven-day week on 27 June 1940 (high) [source: Wikipedia "Soviet calendar", https://en.wikipedia.org/wiki/Soviet_calendar]

**Earliest markers: what is evidence, what is hope**
- Lebombo bone (Border Cave): about 42-43,000 years old, 29 notches. "Lunar calendar" is speculation: the bone is broken at one end, so 29 may be a minimum (med; notch count and break traced only to a weak source, check d'Errico et al. 2012, PNAS) [source: dating, Wikipedia, https://en.wikipedia.org/wiki/Lebombo_bone; notches and break, African Heritage blog, https://afrolegends.com/2019/05/17/the-lebombo-bone-the-oldest-mathematical-artifact-in-the-world/]
- Ishango bone (DR Congo, now Brussels): commonly given as 20,000+ years, dating debated. Marshack's six-month lunar reading is disputed (med) [source: Wikipedia, https://en.wikipedia.org/wiki/Ishango_bone]
- Abri Blanchard bone (France, about 28-30,000 years): Marshack's best-known "moon phase" piece. Critics: he sought a pattern without testing alternatives (med) [source: Science News, https://www.sciencenews.org/article/moon-time-calendar-ancient-human-art]
- A 2023 claim that Ice Age cave signs count lunar months (Bacon et al.) was rejected as unsubstantiated by Nowell, Bahn & Le Quellec (2024) (high) [source: Cambridge Archaeological Journal, https://www.cambridge.org/core/journals/cambridge-archaeological-journal/article/evaluating-the-evidence-for-lunar-calendars-in-upper-palaeolithic-parietal-art/33D4BE1ACD91E3B01A5B2ED83015D36B]
- Warren Field, Aberdeenshire (c. 8000 BC): 12 pits, read as a month-counter reset by midwinter sunrise. Proposed "oldest calendar"; one team's interpretation (med-low) [source: Gaffney et al. 2013, https://intarch.ac.uk/journal/issue34/1/]
- Nabta Playa, Egypt (c. 4800 BC): small stone circle roughly aligned to summer solstice. "Calendar circle" may be a misnomer: its sight-lines are too short and wide for precision (med) [source: Wikipedia, https://en.wikipedia.org/wiki/Nabta_Playa; Malville et al. 1998, https://www.nature.com/articles/33131 (URL not opened)]
- Newgrange, Ireland (c. 3200 BC): midwinter sunrise enters the roof-box and lights the chamber for 17 minutes. Today it begins about 4½ minutes after sunrise (high) [source: Irish OPW, https://www.gov.ie/en/press-release/afff3-newgranges-ancient-secrets-revealed-join-us-for-live-streaming-of-the-winter-solstice; Ray 1989, https://ui.adsabs.harvard.edu/abs/1989Natur.337..343R/abstract]
- Stonehenge: the solstice axis is secure; the "365-day calendar" (Darvill 2022) is not. Magli & Belmonte (2023) rebutted it, and Darvill replied (high that it is contested) [source: Antiquity, https://doi.org/10.15184/aqy.2023.33]
- Nebra sky disc (Germany): about 30 cm, c. 1800-1600 BC. Two gold arcs (added later, one now lost) span 82°, the angle between solstice sunsets at that latitude (51° N). A 2020 attempt to re-date it to the Iron Age was firmly rebutted (high/med) [source: ÖAW, https://www.oeaw.ac.at/en/news/the-nebra-sky-disc-dates-from-the-early-bronze-age; Wikipedia, https://en.wikipedia.org/wiki/Nebra_sky_disc]

## 2. CALENDARS

- Egyptian civil year: 12 × 30 + 5 = 365 days, no leap day; slipped a full day about every 4 years (high) [own calc; background]
- Metonic cycle: 19 years ≈ 235 lunations. Named for Meton of Athens (5th c. BC), but Babylon was using it from the late 6th c. BC (med) [source: Wikipedia, https://en.wikipedia.org/wiki/Metonic_cycle; Livius, https://www.livius.org/articles/concept/calendar-babylonian/]
- Hebrew: 7 leap months in 19 years (years 3, 6, 8, 11, 14, 17, 19). Tradition credits Hillel II (358/9); scholars see gradual standardisation into the 10th c. (med-high) [source: USNO, https://aa.usno.navy.mil/faq/jewish; Mosaic, https://mosaicmagazine.com/observation/history-ideas/2024/01/the-secrets-of-the-jewish-leap-year/]
- Islamic: purely lunar, no intercalation, so Ramadan circles the seasons in about 33 years (high) [own calc]
- Chinese: lunisolar. In 2027 the deciding new moon falls at 23:56 Beijing time on 6 Feb, which is 00:56 on 7 Feb in Seoul. So **New Year is 6 Feb in China and 7 Feb in Korea** (high) [own calc; sources: Hong Kong Observatory, https://www.hko.gov.hk/en/gts/time/calendar/pdf/files/2027e.pdf; Korean date, https://datedb.net/almanac/calendar-2027/]
- Maya: earliest secure date is "7 Deer", San Bartolo, 300-200 BC (high) [source: Stuart et al. 2022, https://ui.adsabs.harvard.edu/abs/2022SciA....8L9290S]. Long Count zero = 11 Aug 3114 BC (proleptic Gregorian). 21 Dec 2012 completed the 13th bʼakʼtun: a rollover, not an end. The correlation is supported by radiocarbon from a Tikal lintel (high) [source: Kennett et al. 2013, https://www.nature.com/articles/srep01597]
- Julian: Caesar stretched 46 BC to 445 days ("year of confusion"), then began a 365¼-day year on 1 Jan 45 BC, advised by Sosigenes (high) [source: Wikipedia "46 BC", https://en.wikipedia.org/wiki/46_BC]
- Gregorian: Thu 4 Oct 1582 was followed by Fri 15 Oct in the first Catholic adopters. Century years are leap only if divisible by 400 (high) [source: WebExhibits, https://webexhibits.org/calendars/year-history.html]
- Britain: Wed 2 Sept 1752 was followed by Thu 14 Sept. Russia: 31 Jan 1918 was followed by 14 Feb. Greece: 15 Feb 1923 was followed by 1 March (high) [source: Wikipedia adoption list, https://en.wikipedia.org/wiki/List_of_adoption_dates_of_the_Gregorian_calendar_by_country]
- Sweden bungled a gradual switch and had a **30 February in 1712** (high) [source: Wikipedia "Swedish calendar", https://en.wikipedia.org/wiki/Swedish_calendar]
- French Republican calendar: adopted Oct 1793; 12 × 30 days in ten-day *décades*, plus 5-6 festival days; dropped from 1 Jan 1806. Decimal time (10 h × 100 min × 100 s = 100,000 s a day) was mandatory only briefly and suspended 7 Apr 1795. A decimal second lasted 0.864 s (high) [source: Napoleon.org, https://napoleon.org/en/history-of-the-two-empires/the-republican-calendar/; Wikipedia, https://en.wikipedia.org/wiki/French_Republican_calendar]
- Era numbering: AD counting devised by Dionysius Exiguus (525), spread by Bede (8th c.). There is no year 0, so 1 BC is followed by AD 1 [background] (high)

**Drift against the mean tropical year (365.24219 d)** [own calc] (high)

| Calendar | Mean year (days) | Error | One day out after |
|---|---|---|---|
| Egyptian civil | 365 | -5 h 49 min/yr | ~4 years |
| Islamic (tabular) | 354.3667 | -10.88 days/yr | lunar by design |
| Julian | 365.25 | +11 min 15 s/yr | 128 years |
| Hebrew | 365.24682 | +6 min 40 s/yr | ~216 years |
| Gregorian | 365.2425 | +27 s/yr | ~3,200 years* |
| Revised Julian (some Orthodox churches) | 365.24222 | +3 s/yr | ~31,000 years |
| Republican / Iranian (equinox-observed) | n/a | self-correcting | n/a |

*Measured against the March-equinox year (365.24237 d), which Easter cares about, the figure is ~7,900 years. Neither forecast is literal, since both the day and the year change.

**What year is 2027?** [own calc with convertdate/hijridate; checked where sourced] (high)

| Calendar | Year(s) overlapping 2027 | New year in 2027 |
|---|---|---|
| Gregorian | 2027 | 1 Jan |
| Hebrew | 5787 → 5788 | 2 Oct (from sunset 1 Oct) |
| Islamic (Umm al-Qura) | 1448 → 1449 AH | ~6 Jun; sighting may shift it |
| Iranian solar | 1405 → 1406 | 21 Mar |
| Chinese | Fire Horse → Fire Goat (dingwei) | 6 Feb |
| Indian national (Saka) | 1948 → 1949 | 22 Mar |
| Coptic | 1743 → 1744 | 12 Sep |
| Ethiopian | 2019 → 2020 | 12 Sep |
| Thai Buddhist | 2570 BE | 1 Jan |
| Japanese | Reiwa 9 | 1 Jan |
| Maya Long Count | 13.0.14.4.4 (1 Jan) → 13.0.15.4.8 (31 Dec) | n/a |
| French Republican (if alive) | 235 → 236 | 23 Sep |

## 3. SHADOW, WATER, SAND, FIRE

- Oldest surviving shadow clock: L-shaped green-slate instrument naming Thutmose III (c. 1479-1425 BC), Berlin ÄM 19744 (high) [source: Ancient Egyptian Astronomy Database, https://aea.mcmaster.ca/index.php/en/database/sundials/l-shaped/sl-berlin-aem-19744]
- Valley of the Kings sundial (13th c. BC): limestone flake, black semicircle in 12 sections, 16 cm baseline, found among workmen's huts (Basel, 2013). It is one of the oldest, **not the oldest** (high) [source: ScienceDaily/Basel, https://www.sciencedaily.com/releases/2013/03/130314085052.htm]
- Karnak water clock (Amenhotep III, c. 1390-1350 BC, Cairo JE 37525): earliest surviving outflow clock. Alabaster-type bucket with month scales for night hours (high) [source: McMaster, https://aea.mcmaster.ca/index.php/en/database/water-clocks/wco-1-amenhotep-iii-karnak]. An official, Amenemhet, claims invention in his 16th-c. BC tomb: his own boast (med) [source: arXiv 1504.03905, https://arxiv.org/pdf/1504.03905]
- Rome's complaint, the first anti-clock rant: see Quotations (Plautus).
- Ctesibius of Alexandria (3rd c. BC): constant-pressure inflow clock with float and pointer; a landmark in self-regulation (high) [source: Oxford Cabinet, https://www.cabinet.ox.ac.uk/node/9787]. "Most accurate clock for 1,800 years" is repeated everywhere, but I found no measurement behind it (low)
- Tower of the Winds, Athens, by Andronikos of Kyrrhos: octagon, eight carved winds, exterior sundials, internal water clock. 2nd or early 1st c. BC, debated. Reopened after 2016 restoration (med-high) [source: World History Encyclopedia, https://www.worldhistory.org/article/1044/tower-of-the-winds]

**Antikythera mechanism**
- Wrecked c. 70-60 BC; 82 fragments, 30 surviving bronze gears, about a third of the device (high) [source: Freeth et al. 2021, https://pmc.ncbi.nlm.nih.gov/articles/PMC7955085]
- Its eclipse dial starts at 205 BC, but that is an *epoch*, not a build date. Proposed build dates include 205 BC, 150-100 BC and about 87 BC; none is settled (high that the epoch is not a build date) [source: build dates, Wikipedia, https://en.wikipedia.org/wiki/Antikythera_mechanism] [source: Jones 2020, ISAW Papers 17, https://archive.nyu.edu/jspui/bitstream/2451/61000/2/Jones%202020%20Epoch%20dates%20of%20the%20Antikythera%20Mechanism%20ISAW%20Papers%2017.pdf]
- Glasgow gravitational-wave statisticians (2024) found its calendar ring had 354-355 holes, so a LUNAR year, not 365 (high) [source: Univ. of Glasgow, https://www.gla.ac.uk/news/headline_1086643_en]
- A 2025 preprint simulated the gears: with published manufacturing errors it would jam within about four months. So either it never worked, or (the authors think likelier) the corroded teeth mislead us (med; not peer reviewed) [source: Szigety & Arenas, https://arxiv.org/abs/2504.00327]

**Further east**
- Su Song's tower, Kaifeng: about 12 m, water-driven, celestial globe and armillary sphere, 36 scoops checked by a lever escapement. Wooden pilot 1088; finished and treatise printed by 1094; seized by the Jin in 1127, moved north and never made to work again (high) [source: Wikipedia, https://en.wikipedia.org/wiki/Su_Song; Science Museum model, https://collection.sciencemuseumgroup.org.uk/objects/co894]. Chinese water-wheel escapement goes back to Yi Xing and Liang Lingzan, 725 (high) [same]
- Al-Jazari's elephant clock, in a book of about 50 machines (1206): a pierced bowl sinks in a tank inside the elephant; each half hour a bird sings, a ball falls into a dragon's mouth and the mahout strikes. Al-Jazari himself said elephant = India/Africa, dragons = China, phoenix = Persia (med-high) [source: National Geographic, https://www.nationalgeographic.com/history/history-magazine/article/ismail-al-jazari-muslim-inventor-called-father-robotics; Oxford Cabinet, https://www.cabinet.ox.ac.uk/node/9789]. Folio: Met Museum 57.51.23
- Incense clocks (China from at least the Song; Japan, Korea): powdered trails in metal seals burning 12 hours to a month. Some used different scents, so you could smell the hour. A 17th-c. Jesuit describes a coil dropping a weight into a brass basin as an alarm (high) [source: JSTOR Daily, https://daily.jstor.org/keeping-time-with-incense-clocks]
- Candle clocks: Asser (893) says King Alfred used six candles of four hours each (med) [source: T. Porck, https://thijsporck.com/2017/06/26/kings-and-candlesticks/]
- Hourglass: medieval, not ancient. First image: Lorenzetti's *Allegory of Good Government*, Siena, 1338. First certain ship's glass: receipt for the English king's ship *La George*, c. 1345 (high) [source: Wikipedia "Hourglass", https://en.wikipedia.org/wiki/Hourglass]

## 4. THE MECHANICAL CENTURIES

- Escapement in one line: a stored force wants to run away; the escapement lets it go one tooth at a time, and the oscillator (foliot, pendulum, balance) decides when. The "tick" is a tooth being caught.
- Nobody knows who invented the mechanical clock, or exactly when. Dunstable Priory's annals for 1283 put a *horologium* above the rood screen, an awkward place for water, so probably mechanical. That is inference (med) [source: Dunstable History Society, https://www.dunstablehistory.co.uk/archives/PQR/Dunstable%20Priory%20in%201283_oldest%20recorded%20mechanical%20clock.htm]
- By the first half of the 14th c. large weight-driven clocks stood in Italian towers (high) [source: NIST, A Walk Through Time, https://www.nist.gov/pml/time-and-frequency-division/popular-links/walk-through-time/walk-through-time-revolution]
- Dondi's astrarium, Padua: finished 1364 after 16 years, 107 wheels and pinions, showed planets; original lost, manuscript survives (high) [source: Linda Hall Library, https://www.lindahall.org/about/news/scientist-of-the-day/giovanni-dondi/; Wikipedia, https://en.wikipedia.org/wiki/Astrarium]
- Salisbury: clock recorded 1386, movement rediscovered in the tower in 1928. "World's oldest working clock" is disputed; some date the surviving iron much later. Beauvais claims 1305 (med) [source: Linda Hall Library, https://www.lindahall.org/about/news/scientist-of-the-day/salisbury-cathedral-clock/]. Wells movement (c. 1392) runs in London's Science Museum (high) [source: Science Museum, https://blog.sciencemuseum.org.uk/winding-the-wells/]
- Prague Orloj: 1410, by Mikuláš of Kadaň, probably with Jan Šindel's astronomy. Oldest astronomical clock still operating. Hanuš, "blinded by the councillors", did not build it (high) [source: Prague City Tourism, https://prague.eu/en/about-the-old-town-astronomical-clock/]
- Galileo: his earliest pendulum document is a letter of 29 Nov 1602. In 1641, blind, he dictated a pendulum-clock design to his son Vincenzo, who never finished it (high) [source: SciELO, https://scielo.br/j/rbef/a/hcY64jLQvyCBxfzqttfNC6b/; A. Johnstone, https://www.cs.rhul.ac.uk/~adrian/timekeeping/galileo/]
- **Huygens**, end of December 1656; patent 16 June 1657; built by Salomon Coster (the oldest, 1657, is at Rijksmuseum Boerhaave). Error fell to under 1 min/day, later under 10 s/day (high) [source: NIST Walk; APS News, https://www.aps.org/apsnews/2017/06/huygens-patents-first-pendulum-clock]. Before that, about 15 min/day (med) [source: Hoyng & Nieuwenhuizen, https://arxiv.org/abs/1604.06681]
- Balance spring, c. 1675 (Huygens; Hooke claimed priority): watches improved to about 10 min/day (high/med) [source: NIST Walk]
- Tompion's two year-going clocks for Greenwich (1676), 13-ft pendulums behind the panelling. Flamsteed used them to "prove" that the Earth turns uniformly (high) [source: RMG, https://www.rmg.co.uk/collections/objects/rmgc-object-202113]
- Graham (1721): temperature-compensated pendulum, about 1 s/day (high) [source: NIST Walk]

**Longitude**
- Principle: 15° of longitude per hour, so 4 s of clock error = 1 arcminute = 1 nautical mile at the equator. The 1714 Act offered £20,000 for ½° (30 nmi), i.e. 2 minutes of time over the voyage (high) [source: Wikipedia, https://en.wikipedia.org/wiki/Longitude_rewards; own calc]
- H1 to Lisbon 1736; H2 never sea-trialled; H3 took 19 years; H4 (1759) is a large watch beating five times a second (high) [source: RMG, https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem]
- **Jamaica, 1761-62:** 81 days 5 hours out, found 5 s slow (often 5.1), about 1¼ arcmin, ~1 nmi. BUT this is after correcting for a pre-declared losing rate of 24/9 s per day; uncorrected, it had lost about 3 min 36.5 s (high) [source: Wikipedia citing Gould 1923 and Rees, https://en.wikipedia.org/wiki/John_Harrison]
- **Barbados, 1764:** error 39.2 s over 47 days, under 10 nmi, three times better than required (med; another secondary source gives 38.4 s) [source: https://pro.unibz.it/staff2/fzavatti/corso/harrison.html; Wikipedia citing Gould p. 60]
- **Greenwich, 1766-67:** H4 "did not perform well" in a ten-month test, a fact often left out (high) [source: RMG, same URL]
- Harrison's payments totalled £23,065 but he never received "the prize" as such (med) [source: Wikipedia "Longitude rewards"]

**Later refinements**
- Riefler (1889): 0.01 s/day (high) [source: NIST Walk]. Shortt free pendulum (1921): about 1 s/year; a 1984 test found stability of 200 µs/day, equal to 1 s in 12 years, and it was sensing the Moon and Sun's tidal pull (high) [source: Wikipedia citing Boucheron 1985-86, https://en.wikipedia.org/wiki/Shortt%E2%80%93Synchronome_clock]
- Wristwatches: Breguet made one for Caroline Murat, Queen of Naples (ordered 1810, delivered 1812, now lost) (high) [source: Louvre/Breguet, https://mini-site.louvre.fr/breguet/EN/html/1.2.1.6.html]. Men thought them feminine until the First World War (high) [source: Bloomberg, https://www.bloomberg.com/news/articles/2019-09-24/how-world-war-i-changed-watches-forever]

**Added while writing chapter 4**
- Strasbourg cathedral clocks: first 1352-54; second completed 1574 (Dasypodius, Habrecht); present movement by Schwilgué, built 1838-43 (sources differ on the inauguration date) (high) [source: https://en.wikipedia.org/wiki/Strasbourg_astronomical_clock]
- H4 is about 13 cm across and ticks five times a second; the Board held back the second £10,000 until "other makers could produce similar timekeepers" (high) [source: RMG, https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem; size, Wikipedia "John Harrison"]
- Final payment of £8,750 voted by Parliament in 1773, when Harrison was 80 (high) [source: https://en.wikipedia.org/wiki/John_Harrison]
- Foucault pendulum, Panthéon: 67 m, period about 16.5 s (high) [source: https://en.wikipedia.org/wiki/List_of_Foucault_pendulums]
- Met table clock 17.190.634, 1568: signed Caspar Behaim, movement *probably* Jeremias Metzger; 36.2 cm high (med; the Met page itself could not be opened, read through a search summary and the Met API) [source: https://www.metmuseum.org/art/collection/search/209211]
- Farming reached Greece about 7000-6500 BC (high) [source: https://en.wikipedia.org/wiki/Neolithic_Greece]

## 5. ONE TIME FOR ALL

- Before railways every town kept its own noon. Bristol ran about 10 min behind London, Oxford 5 (high) [source: https://secretbristol.com/corn-exchange-clock-bristol-time/]
- Great Western Railway adopted London time in Nov 1840; the Railway Clearing House in 1847 (high) [source: Wikipedia "Railway time", https://en.wikipedia.org/wiki/Railway_time]
- Law lagged 40 years. Statutes (Definition of Time) Act, 2 Aug 1880: Greenwich time for Great Britain, *Dublin* time for Ireland until 1916 (high) [source: Wikipedia, https://en.wikipedia.org/wiki/Statutes_(Definition_of_Time)_Act_1880]
- USA/Canada: railways switched at noon on 18 Nov 1883, the "day of two noons", on the authority of a trade association. Congress legislated only in 1918 (high) [source: Library of Congress, https://blogs.loc.gov/law/2024/11/whose-time-is-it-anyway-a-brief-history-of-standardized-time-zones-in-the-united-states/]
- Washington, Oct 1884: Greenwich chosen 22-1 with 2 abstentions. San Domingo voted no; France and Brazil abstained. On the day (13 Oct) the count was 21-1-2; Salvador's vote brought the final record to 22 (high) [source: Conference Protocols, Gutenberg 17759, https://www.gutenberg.org/files/17759/17759.txt]
- Time balls: Wauchope's prototype at Portsmouth 1829; Greenwich 1833, still dropping at 13:00 daily (high) [source: Kinns, https://adsabs.harvard.edu/pdf/2010JAHH...13..194K; RMG, https://www.rmg.co.uk/collections/objects/rmgc-object-79752]
- Ruth Belville sold Greenwich time in person from 1892 to about 1940, continuing a family round begun by her father in 1836, carrying an Arnold pocket chronometer (high) [source: RMG, https://www.rmg.co.uk/stories/time/greenwich-time-lady-ruth-belville]

**Time zones today** [tzdata 2026f, own count; other sources as given]
- 37 distinct standard offsets from UTC, 39 counting summer time, not 24 (high)
- China: one zone, UTC+8, across a width that had five before 1949; Xinjiang informally keeps UTC+6. At the Wakhjir Pass into Afghanistan the clock jumps 3½ hours (high) [source: Wikipedia, https://en.wikipedia.org/wiki/Time_in_China]
- Quarter-hours: Nepal +5:45, Chatham Islands +12:45, Eucla (Australia) +8:45 (high)
- Kiribati's Line Islands sit at +14 and skipped 31 Dec 1994. Samoa and Tokelau skipped Fri 30 Dec 2011 (high) [source: R. van Gent, Utrecht, https://webspace.science.uu.nl/~gent0113/idl/idl_recent.htm]

**Daylight saving**
- Franklin (1784) wrote a joke about waking Parisians to save candles; he did not propose moving clocks (high) [source: Franklin Institute, https://fi.edu/en/science-and-education/benjamin-franklin/daylight-savings-time]
- Real proposers: George Hudson, New Zealand insect collector (1895), then William Willett in Britain (1907). First used: Port Arthur, Ontario, 1 July 1908. First national use: Germany and Austria, 30 April 1916 (high) [source: timeanddate, https://www.timeanddate.com/time/dst/history.html; PopSci, https://www.popsci.com/science/myths-about-daylight-saving-time/]
- Energy: across 162 estimates in 44 studies, mean saving 0.34% of electricity on DST days, larger far from the equator (high) [source: Havranek et al., https://mpra.ub.uni-muenchen.de/74518/]. In Indiana household demand *rose* about 1% (high) [source: Kotchen & Grant, https://www.nber.org/papers/w14429]
- Status, Dec 2026: British Columbia (March 2026) and Alberta have stopped changing clocks. The US House passed permanent DST on 14 July 2026; the Senate blocked fast-track passage on 15 Dec 2026. EU abolition is stalled (med-high; volatile) [source: RTÉ, https://www.rte.ie/lifestyle/living/2026/0323/1564728-everything-you-need-to-know-about-the-clocks-changing-in-2026; E&E News, https://www.eenews.net/articles/senate-republican-blocks-daylight-saving-bill/; CTV, https://www.ctvnews.ca/edmonton/alberta-legislature/article/albertas-smith-says-first-year-with-no-time-changes-will-be-telling/]

**Clock discipline**
- E. P. Thompson (1967) argued that industrial capitalism replaced task-time with clock-time. The Crowley Iron Works "Law Book" (c. 1700, 100,000+ words) already had time-sheets, a time-keeper and fines (high) [source: Thompson, https://libcom.org/article/time-work-discipline-and-industrial-capitalism-e-p-thompson]
- Counterweight: Glennie & Thrift, *Shaping the Day* (2009), show precise clock-time was widely used in England centuries before factories (high) [source: review, https://muse.jhu.edu/article/407452/pdf]
- F. W. Taylor took a stopwatch to jobs at Midvale Steel, Philadelphia, from the early 1880s (med) [source: American Heritage, https://www.americanheritage.com/frederick-winslow-taylor]

## 6. INTO THE ATOM

- Quartz: Marrison and Horton, Bell Labs, shown Oct 1927, crystal at 100 kHz, about 0.01 s/day (high/med) [source: Guinness, https://www.guinnessworldrecords.com/world-records/754830-first-quartz-clock; Wikipedia, https://en.wikipedia.org/wiki/Quartz_clock]. In the mid-1930s Berlin quartz clocks (Scheibe & Adelsberger) showed the length of the day itself wobbling by ±1.5 ms with the seasons: **the clock had caught the Earth out** (high) [source: Scheibe & Adelsberger, https://www.itmz.uni-rostock.de/storages/uni-rostock/Andere/AUR/Mitschke/Zeitmessung_Allgemein/Scheibe_Adelsberger_1949.pdf]
- First quartz wristwatch: Seiko Astron, 25 Dec 1969, ±0.2 s/day, 450,000 yen, about the price of a car (high) [source: Seiko Museum, https://museum.seiko.co.jp/en/knowledge/Quartz01/]
- First atomic clock: ammonia, US National Bureau of Standards, 1949, no better than quartz. First *useful* one: Essen & Parry's caesium clock, NPL, first run 24 May 1955, 1 s in 300 years (high) [source: NIST, https://www.nist.gov/atomic-clocks/brief-history-atomic-time; Science Museum, https://collection.sciencemuseumgroup.org.uk/objects/co855]
- Essen with Markowitz (USNO) matched caesium to astronomical time over 1955-58: 9,192,631,770 ± 20 Hz (high) [source: Scientific American, https://www.scientificamerican.com/article/how-does-one-arrive-at-th/]. In 1967 the CGPM defined the second as the duration of 9,192,631,770 periods of that radiation (high) [source: BIPM]
- Subtle point: that number inherits the *astronomical* second of the 18th-19th centuries. Real days are now slightly longer, which is why leap seconds arose (high) [source: IERS constants: 86,400 s corresponds to the 19th-century mean day]

**How UTC is made**
- There is no master clock. About 450 clocks in about 85 laboratories send data to the BIPM near Paris (high) [source: BIPM, https://www.bipm.org/en/-/2024-02-23-circulart-updates]. They are averaged into a free-running scale (EAL), whose rate is steered by the best primary clocks to give TAI; UTC = TAI minus whole seconds (37 since 1 Jan 2017)
- The result is a monthly report, Circular T: "the time" is known exactly only weeks later. No. 467 (11 Dec 2026) compares some 85-89 local UTCs and lists **six optical clocks** (Yb, Sr and Yb⁺) among the standards calibrating TAI in November 2026. GPS's broadcast UTC was within about 3 ns that month (high) [source: BIPM Circular T 467, https://webtai.bipm.org/ftp/pub/tai/Circular-T/cirthtm/cirt.467.html; own count]
- GPS: satellite clocks gain 45 µs/day from weaker gravity and lose 7 from speed: net +38 µs/day, worth ~10 km of ranging error per day if ignored (high) [source: Pogge, Ohio State, https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html]

**Leap seconds: rise and fall**
- 27 added since 1972, the last on 31 Dec 2016; none ever removed. IERS Bulletin C 72 (6 July 2026) announced none for Dec 2026 (high) [source: IERS, https://datacenter.iers.org/data/latestVersion/bulletinC.txt]. With the new rule in force before June 2027, 2016's was almost certainly the last ever
- 2022 CGPM: raise the tolerance "by, or before, 2035". 2026 CGPM brought it forward because experts put the chance of a first *negative* leap second at 30% by 2035, with remedial cost likened to the millennium bug (high) [source: draft Res. C, https://www.bipm.org/documents/d/guest/cgpm-2026-draft-resolutions]
- Agnew (2024): melting polar ice slows the spin and postponed the negative leap second from 2026 to 2029 (high as a published projection) [source: Nature 628, 333, https://ui.adsabs.harvard.edu/abs/2024Natur.628..333A]
- Shortest day on record (since 1973 in this series): 5 July 2024, 1.66 ms short. **Annual mean excess over 86,400 s, in ms** [own calc, IERS finals] (med-high): 1973 +3.04; 1986 +1.24; 1993 +2.36; 2003 +0.27; 2016 +1.34; 2020 0.00; 2021 -0.18; 2022 -0.25; 2023 -0.08; 2024 -0.10; 2025 -0.08; **2026 +0.53 (to 23 Dec)**. The feared negative second was receding just as leap seconds were voted out
- UT1-UTC on 23 Dec 2026: -0.114 s. When does it reach an hour? The resolution says the limit gives "several centuries"; the CCTF president said "several millennia"; the press said over 1,000 years. Quote as "many centuries" (high) [source: CCTF statement, https://www.bipm.org/documents/d/guest/statement-cctf-president-cgpm-2026]
- Also in Oct 2026: Resolution 6 begins defining a reference time for the **Moon** (high) [same]

**Optical clocks** (fractional uncertainty)
- Caesium fountain NIST-F4 (2025): 2.2 × 10⁻¹⁶; would be off by under 1 s since the dinosaurs of 100 million years ago (high) [source: NIST, https://www.nist.gov/news-events/news/2025/04/new-atomic-fountain-clock-joins-elite-group-keeps-world-time]
- Strontium lattice, JILA (2024): 8.1 × 10⁻¹⁹ (high) [source: PRL 133, 023401, https://doi.org/10.1103/PhysRevLett.133.023401]
- Aluminium ion, NIST (July 2025): 5.5 × 10⁻¹⁹ (high) [source: PRL, https://doi.org/10.1103/hb3c-dk28]
- Calcium ion, Wuhan (2026): 4.4 × 10⁻¹⁹ (high) [source: arXiv 2506.17423, https://arxiv.org/abs/2506.17423]
- **Lutetium ion, Singapore (Sept 2026): 1.2 and 1.3 × 10⁻¹⁹** for two clocks, agreeing to 5.7 × 10⁻¹⁹ over 200 h (high) [source: Arnold et al., https://doi.org/10.1038/s41586-026-11072-8; preprint https://arxiv.org/abs/2512.07346]. Meaning: 1 s in about 260 billion years, roughly 19 times the age of the universe [own calc at 1.2 × 10⁻¹⁹]. At this level, raising a clock by about 1 mm changes its rate measurably in principle [own calc]
- **Redefinition of the second:** Resolution 4 (Oct 2026) asks for a proposal at the 29th CGPM in **2030**, with a start date to follow. No consensus yet on one atom or a weighted basket of several (high) [source: BIPM, https://www.bipm.org/en/cgpm-2026/resolution-4]

**The nuclear clock**
- Thorium-229 has a uniquely low nuclear transition (~8.4 eV, 148 nm, ultraviolet) that a laser can drive. Smaller and better shielded than an electron shell, so potentially more robust and a sensitive probe of dark matter and drifting constants [148 nm and the last two points: arXiv abstracts below; 8.4 eV: background]
- 2003 Peik & Tamm propose it; 2024 first laser excitation (PTB/TU Wien), then JILA links it to a strontium clock: 2,020,407,384,335(2) kHz (high) [source: Zhang et al., Nature 633, https://arxiv.org/abs/2406.18719]
- 2026: closed-loop clocks. PTB/TU Wien instability 3 × 10⁻¹²/√τ, near 10⁻¹⁵ after a day; Tsinghua 5 × 10⁻¹³/√τ, with crystals grown from 1.4 µg of thorium (high) [source: https://arxiv.org/abs/2606.04997; https://arxiv.org/abs/2606.08870; https://www.nature.com/articles/s41586-026-11084-4; https://www.nature.com/articles/s41586-026-11122-1; 1.4 µg from Physics World, URL in §0]

## 7. DATASET: ACCURACY OF CLOCKS (typical error, seconds per day)

Mixed quantities: early rows are rough daily errors, atomic rows are systematic uncertainty × 86,400. Say so in the caption. Plot rows marked * as bands or hollow markers.

```csv
year,clock,seconds_per_day,basis,confidence
1350,Verge-and-foliot tower clock*,900,"~15 min/day; estimates run from 1-2 h down to a few min",med
1657,Huygens-Coster pendulum clock,60,"under 1 min/day (NIST)",high
1670,Refined Huygens pendulum,10,"under 10 s/day (NIST)",high
1675,Balance-spring watch,600,"10 min/day (NIST)",med
1721,Graham compensated pendulum,1,NIST,high
1761,Harrison H4 (Jamaica; rate-corrected),0.06,"5.1 s / 81 d",med
1764,Harrison H4 (Barbados; rate-corrected),0.83,"39.2 s / 47 d",med
1889,Riefler regulator,0.01,NIST,high
1921,Shortt free pendulum,0.003,"~1 s/yr",high
1927,Marrison quartz clock,0.01,Wikipedia caption,med
1955,Essen-Parry caesium,9e-6,"1 s in 300 yr",high
1969,Seiko Astron wristwatch,0.2,Seiko Museum,high
2002,NIST-F1 caesium fountain,8e-11,"30 ns/yr (NIST)",high
2025,NIST-F4 caesium fountain,1.9e-11,2.2e-16,high
2024,JILA strontium lattice,7.0e-14,8.1e-19,high
2025,NIST aluminium ion,4.8e-14,5.5e-19,high
2026,Wuhan calcium ion,3.8e-14,4.4e-19,high
2026,Singapore lutetium ion,1.0e-14,1.2e-19,high
```
Sources: NIST Walk (URL in §4) and entries above; verge from arXiv 1604.06681 and https://en.wikipedia.org/wiki/Verge_escapement; NIST-F1 from https://www.nist.gov/pml/time-and-frequency-division/popular-links/walk-through-time/walk-through-time-atomic-age-time.
- **Water clocks and sundials are deliberately absent:** I found no trustworthy measured figure. If you need a mark, draw a labelled "tens of minutes?" band. An uncorrected sundial is up to 16 min off clock time by nature, not by error.
- NIST rates H4 at "one-fifth of a second a day", between the two trials.
- Bonus: Burgess Clock B, built to Harrison's ideas, lost 5/8 s in 100 days at Greenwich in 2015 (0.006 s/day), a record for a pendulum in free air. Harrison's claim, mocked in his day, held (high) [source: Wikipedia, https://en.wikipedia.org/wiki/Martin_Burgess; the RMG report page now returns 404]

## 8. TRUE ANECDOTES

1. **The woman who sold time.** In 1908 a director of a rival telegraph time company publicly mocked Ruth Belville's methods and hinted she used her femininity. The press besieged her and sales rose (high) [source: https://en.wikipedia.org/wiki/Ruth_Belville]
2. **Ten o'clock is ten o'clock.** Dorchester, 1858: a man lost his case because the court clock ran on Greenwich time; by the town clock it was still 1½ minutes to ten. On appeal he won (high) [source: https://dorchestercivicsociety.org.uk/dorchester-time/]
3. **The Balkan oven clocks.** Early 2018: a Serbia-Kosovo power dispute dragged Europe's grid slightly under 50 Hz, and mains-timed clocks (ovens, bedside radios) across continental Europe fell nearly six minutes behind (high) [source: NPR, https://www.npr.org/sections/thetwo-way/2018/03/07/591528390/]
4. **Two minute hands.** Bristol's Corn Exchange clock still shows both local and London time. In Oxford, Christ Church's Great Tom rings 101 times at 9.05 pm, which is 9 pm Oxford time (high) [source: https://secretbristol.com/corn-exchange-clock-bristol-time/; https://en.wikipedia.org/wiki/Great_Tom]
5. **Beagle's 22 chronometers.** Darwin's ship carried 22. After five years round the world the summed times exceeded 24 hours by 33 seconds; FitzRoy thought that inexplicably large (med-high) [source: https://en.wikipedia.org/wiki/Ship%27s_chronometer_from_HMS_Beagle]
6. **Paid by the stick.** In Japan a geisha's time was billed by incense sticks burned, a practice that lasted until 1924 (med) [source: https://en.wikipedia.org/wiki/Incense_clock]
7. **A pendulum that feels the Moon.** The 1984 Shortt test above: a 1920s clock detecting tides in gravity (high)
8. **The missing Friday.** Samoa went from Thursday 29 to Saturday 31 December 2011 to share a weekday with its trading partners (high) [source: van Gent, above]
9. **"Dinosaur" units.** "Second" means "second small part"; the minute was the first (high) [source: Lombardi, above]
10. **Lunar New Year 2027** falls on different days in Beijing and Seoul because of four minutes (high) [§2]

## 9. QUOTATIONS (wording checked at the source given unless noted)

- "The gods confound the man who first found out / How to distinguish hours! Confound him, too, / Who in this place set up a sun-dial / To cut and hack my days so wretchedly / Into small portions!" Attributed to Plautus (c. 200 BC) by Aulus Gellius, *Attic Nights* 3.3; tr. Thornton & Warner. Authorship was doubted even in antiquity (high) [https://cts.perseids.org/read/latinLit/phi1254/phi001/perseus-eng1/3.3]
- "...the exact hour I cannot tell you—it's easier to get philosophers to agree than timepieces..." Seneca, *Apocolocyntosis* 2, AD 54; tr. A. P. Ball, 1902 (high) [https://en.wikisource.org/wiki/Apocolocyntosis]
- "There was even railway time observed in clocks, as if the sun itself had given in." Dickens, *Dombey and Son* (1846-48), ch. 15 (high) [https://www.gutenberg.org/ebooks/821]
- "Ten o'clock is ten o'clock according to the time of the place... Neither can the time be altered by a railway company whose railway passes through the town." Court of Exchequer, *Curtis v. March*, 25 Nov 1858 (med; via local society, check 3 Hurlstone & Norman 866)
- "The Sun is no longer to boss the job. People—all 55,000,000 of them—must eat, sleep and work as well as travel by railroad time." *Indianapolis Sentinel*, 21 Nov 1883 (high) [https://www.environmentandsociety.org/exhibitions/railroad/adoption-railroad-time]
- "The clocks at the factories were often put forward in the morning and back at night, and instead of being instruments for the measurement of time, they were used as cloaks for cheatery and oppression." *Chapters in the Life of a Dundee Factory Boy* (Dundee 1887 ed., p. 10), quoted in Thompson 1967 (high)
- "In the past the man has been first; in the future the system must be first." F. W. Taylor, *Principles of Scientific Management* (1911), introduction (high) [https://www.gutenberg.org/ebooks/6435]
- "The clock, not the steam-engine, is the key-machine of the modern industrial age." Lewis Mumford, *Technics and Civilization* (1934), p. 14 (high) [https://en.wikipedia.org/wiki/Technics_and_Civilization]
- "If... we wish to obtain standards of length, time and mass which shall be absolutely permanent, we must seek them not in the dimensions, or the motion, or the mass of our planet, but in the wavelength, the period of vibration, and the absolute mass of these imperishable and unalterable and perfectly similar molecules." J. C. Maxwell, British Association, Liverpool, 1870: he foresaw the atomic clock (high; via Physics World) [https://physicsworld.com/a/si-gets-a-makeover/]
- "We invited the director... to come and witness the death of the astronomical second and the birth of atomic time." Louis Essen on 1955, written later (high; via NIST)
- Spare: Harrison on H4, "...neither any other Mechanical or Mathematical thing in the World that is more beautiful or curious in texture than this my watch or Timekeeper for the Longitude" (med: reached only through Sobel, *Longitude*) [https://erenow.org/common/longitudethetruestory/10.php]

## 10. MYTHS & TRAPS

- **"Leap seconds end in 2035."** Superseded: 20 May 2027.
- **"Leap hour" is not scheduled.** The resolution sets a one-hour limit and says nothing about how it would be corrected.
- **"Give us our eleven days" riots:** no good evidence they happened. The slogan is on a banner in Hogarth's *An Election Entertainment* (c. 1755), an election satire (high) [source: R. Poole 1995, https://insight.cumbria.ac.uk/id/eprint/684/]
- **Franklin invented DST / DST was for farmers.** Both false; US farmers fought it.
- **Galileo and the swinging lamp of Pisa:** told by Viviani after Galileo's death; unconfirmed.
- **Hanuš blinded at Prague:** legend.
- **Hourglasses in antiquity:** no evidence before the 14th c.
- **1884 created time zones:** no. It chose a meridian and a universal day; it adopted no zone system.
- **24 time zones:** 37-39 offsets.
- **"The 29-notch lunar calendar":** see Lebombo. Say "tally", not "calendar".
- **Harrison won the prize / H4 was 5 seconds out, full stop:** see the rate correction and the poor Greenwich test.
- **Accuracy is not precision or stability.** The nuclear-clock numbers are *instability*; do not plot them with accuracy. Record holders also change yearly: date every claim.
- **"The atomic clock ticks 9 billion times a second."** Nothing ticks: it counts microwave cycles that make caesium atoms flip.
- **Nepal's +5:45:** I found conflicting adoption years (1956 vs 1986). Give no date.
- **"50 wristwatches to 1 pocket watch by 1930":** widely copied, no source found. Avoid.
- **NIST's Walk** says medieval Europe's technology "virtually ceased". Do not repeat that; its clock figures are fine.
- **Not verified, so omitted:** the 1073 Chinese drought origin of incense clocks; Robertus Anglicus' 1271 clockmaker remark; any accuracy figure for Su Song.

## 11. ADDED WHILE WRITING PART 1 (28 Dec 2026)

Checked against the source given, in some cases through a search summary of it. "Computed" means calculated for this book; the scripts are in `book/tools/` and `book/lib/`.

**Prologue**
- One minute of the world: 252 births, 121 deaths [UN, Vital Statistics Report, Series A 2026, https://unstats.un.org/unsd/demographic-social/products/vitstats/Sets/Series_A_2026.pdf]; about 44 lightning flashes a second [NASA, https://ntrs.nasa.gov/search.jsp?R=20020051098]. Red blood cells: 2-3 million a second (med; estimates differ); all cells about 330 billion a day [Sender & Milo 2021, doi:10.1038/s41591-020-01182-9]. Orbit, sunlight, caesium and fingernail figures computed.
- "Time" is the most used noun, then "person" and "year" (Oxford English Corpus, June 2006) (high) [https://www.nbcnews.com/id/wbna13474716]

**Chapters 1 and 2**
- Moon phases, equation of time and analemma for 2027: computed from JPL DE421. Extremes +16 min 27 s (3 Nov) and -14 min 12 s (11 Feb).
- Newgrange: light enters for 17 minutes around the winter solstice; passage 19 m (high) [Ray 1989, https://ui.adsabs.harvard.edu/abs/1989Natur.337..343R/abstract]
- Nebra disc: 32 stars, two edge arcs of 82 degrees, five phases of making (high) [https://en.wikipedia.org/wiki/Nebra_sky_disc; https://www.oeaw.ac.at/en/news/the-nebra-sky-disc-dates-from-the-early-bronze-age]
- Senenmut: facsimile by C. K. Wilkinson [https://www.metmuseum.org/art/collection/search/544566]; reading of the 24-part circles left open [https://aea.mcmaster.ca/index.php/en/database/ars/ar1-type-menu/tomb-of-senenmut]
- 46 BC had 445 days = 355 + 23 + 67 (high)
- No evidence of "eleven days" riots [Poole 1995, https://insight.cumbria.ac.uk/id/eprint/684/]
- "It is no holiday if you have to have it alone": letter to Pravda, 1929 (med; read in translation) [https://www.history.com/news/soviet-union-stalin-weekend-labor-policy]

**Chapter 3**
- Karnak water jar: shape and month scales [https://aea.mcmaster.ca/index.php/en/database/water-clocks/wco-1-amenhotep-iii-karnak]. Computed: outflow speed of level stays within 16% until nine tenths of the depth is gone.
- Ctesibius [https://www.cabinet.ox.ac.uk/node/9787; https://mathshistory.st-andrews.ac.uk/HistTopics/Water_clocks/]; Tower of the Winds, 12 m, eight sides [https://www.worldhistory.org/article/1044/tower-of-the-winds]
- Su Song [https://collection.sciencemuseumgroup.org.uk/objects/co894]; al-Jazari and incense clocks [https://www.cabinet.ox.ac.uk/node/9789]
- Kenyah shadow pole [Hose & McDougall 1912; picture https://wellcomecollection.org/works/uxynse9t]

**Chapter 5**
- Bristol Corn Exchange clock with two minute hands [https://atlasobscura.com/places/corn-exchange-dualtime-clock]; *Curtis v. March* [https://dorchestercivicsociety.org.uk/dorchester-time/]
- London-Bristol in 1841 in about four hours, most of a day by coach (med: widely repeated, period timetable not seen)
- French station clocks: outside Paris time, inside five minutes slow until 1911 (high) [https://en.wikipedia.org/wiki/Railway_time; IANA tz list]
- 1884 vote on 13 Oct: 21 ayes, 1 no, 2 abstentions; Salvador added later, 22. Greenwich charts: 65% of ships, 72% of tonnage. Letters proposed Jerusalem, Bethlehem and the Great Pyramid (high) [Gutenberg 17759]
- France, law of 9 March 1911: Paris mean time "retarded by nine minutes twenty-one seconds" (high)
- Ruth Belville: from 1892 to about 1940; father from 1836, then mother; about GBP 4 a year (high) [https://www.rmg.co.uk/stories/time/greenwich-time-lady-ruth-belville]
- Computed from tz 2026e and 5,761 land points: 58% of land keeps within 30 minutes of the Sun, 39% is more than 30 minutes ahead, under 3% is behind. Kashgar 2 h 56 ahead, Nome 2 h 02, Vigo 1 h 35, Mendoza 1 h 35 (standard time).

**Chapter 6**
- Maxwell 1870 confirmed word for word, with the spelling "wave-length", in *Scientific Papers* II (1890) [https://archive.org/details/scientificpapers02maxwuoft]
- Seasonal length of day: April is about 1.1 ms longer than July, both in 1962-90 and 2015-26. Computed from IERS EOP 20 C04.
- 28th CGPM: UTC runs without leap seconds from 20 May 2027; limit of one hour on UT1-UTC [https://www.euronews.com/next/2026/10/16/global-timekeeping-rules-change-leap-second-scrapped-from-2027; section 6 above]
- GPS: about 20,200 km, some 30 satellites in service (32 in Apr 2026) [https://www.gps.gov/node/198; Lockheed Martin 2026]. Signal delays on p. 72 computed from the drawing's geometry: 68 to 74 ms.
- GPS ranging drift without relativity: 38 us x c = 11.4 km a day.

## SOURCES (main)

- Agnew, D. C. "A global timekeeping problem postponed by global warming." *Nature* 628, 333 (2024). doi:10.1038/s41586-024-07170-0
- Arnold, K. J. et al. "Lu⁺ optical frequency references with accuracy verified at the 19th digit." *Nature* (2026). doi:10.1038/s41586-026-11072-8
- BIPM. Resolutions 4, 5, 6 of the 28th CGPM (2026). doi:10.59161/CGPM2026RES4E; doi:10.59161/CGPM2026RES5E
- BIPM. *Circular T* 467 (11 Dec 2026). https://webtai.bipm.org
- Boucheron, P. H. "Just how good was the Shortt clock?" *NAWCC Bulletin* 235 (1985) (via Wikipedia)
- Bultrighini, I. chapter on the planetary week (UCL Discovery 10115451)
- Dimarcq, N. Statement by the CCTF President (15 Oct 2026). https://www.bipm.org/documents/d/guest/statement-cctf-president-cgpm-2026
- Freeth, T. et al. "A Model of the Cosmos in the ancient Greek Antikythera Mechanism." *Sci. Reports* 11, 5821 (2021). doi:10.1038/s41598-021-84310-w
- Gaffney, V. et al. "Time and a Place." *Internet Archaeology* 34 (2013). doi:10.11141/ia.34.1
- Havranek, T., Herman, D., Irsova, Z. "Does Daylight Saving Save Electricity? A Meta-Analysis." MPRA 74518 (2016); later *Energy Journal*
- Hoyng, P., Nieuwenhuizen, T. "Dynamics of the verge and foliot clock escapement." arXiv:1604.06681 (2016)
- Huang, B. et al. "A nuclear clock synchronized to ²²⁹Th." arXiv:2606.08870 (2026)
- IERS. Useful constants; Bulletin C 72; finals.all.iau2000 (accessed 28 Dec 2026)
- International Conference... for the Purpose of Fixing a Prime Meridian (1884). Project Gutenberg 17759
- Jones, A. "The epoch dates of the Antikythera Mechanism." *ISAW Papers* 17 (2020)
- Kennett, D. J. et al. "Correlating the Ancient Maya and Modern European Calendars." *Sci. Reports* 3, 1597 (2013). doi:10.1038/srep01597
- Kotchen, M., Grant, L. "Does Daylight Saving Time Save Energy?" NBER 14429 (2008)
- Lombardi, M. in *Scientific American* (2007); NIST copy https://tf.nist.gov/general/pdf/2209.pdf
- Magli, G., Belmonte, J. A. "Archaeoastronomy and the alleged 'Stonehenge calendar'." *Antiquity* (2023). doi:10.15184/aqy.2023.33
- Marshall, M. C. et al. "High-Stability Single-Ion Clock with 5.5 × 10⁻¹⁹ Systematic Uncertainty." *PRL* (2025). doi:10.1103/hb3c-dk28
- NIST. *A Walk Through Time* (content as of 2004); *A Brief History of Atomic Time*
- Nowell, A., Bahn, P., Le Quellec, J.-L. *Cambridge Archaeological Journal* (2024)
- Poole, R. "'Give us our eleven days!'" *Past & Present* 149, 95-139 (1995)
- Royal Museums Greenwich. "Who was John Harrison?"; "Ruth Belville"; collection pages
- Stephenson, F. R., Morrison, L. V., Hohenkerk, C. Y. *Proc. R. Soc. A* 472, 20160404 (2016)
- Stuart, D. et al. "An early Maya calendar record from San Bartolo." *Science Advances* 8 (2022)
- Szigety, E. G., Arenas, G. F. arXiv:2504.00327 (2025)
- Thompson, E. P. "Time, Work-Discipline, and Industrial Capitalism." *Past & Present* 38, 56-97 (1967)
- Toscani De Col, L. et al. "A thorium-229 optical nuclear clock with feedback loop." arXiv:2606.04997 (2026)
- Zhang, C. et al. "Frequency ratio of the ²²⁹ᵐTh nuclear isomeric transition and the ⁸⁷Sr atomic clock." *Nature* 633 (2024)
- Wikipedia pages are cited where they were the page actually read; replace with the underlying reference (e.g. Gould 1923) before print where possible.
