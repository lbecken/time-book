# 04 - THE PHYSICS OF TIME: verified fact dossier

Status tags: **[E]** established / **[D]** debated / **[S]** speculative. Confidence: H / M / L. **[calc]** = computed here in Python (c = 299,792,458 m/s; g = 9.80665 m/s²; year = 365.25 d; CODATA G, k). Research date: 28 Dec 2026. Short source names map to the SOURCES list at the end.

---

## 0. THE 2026 ROYAL INSTITUTION CHRISTMAS LECTURES

- Lecturer: Jim Al-Khalili, on "the awe-inspiring science of time". BBC Four and iPlayer, 27, 28 and 29 December 2026 at 7 pm; Ri YouTube (outside UK) 4, 6 and 8 January 2027. [source: Ri lectures page, https://www.rigb.org/christmas-lectures] (H)
- Filmed 8, 10 and 12 December 2026 in the Ri theatre. [source: SLCU Cambridge, https://www.slcu.cam.ac.uk/events/royal-institution-christmas-lectures-livestream-2026] (H)
- Questions posed: Does time have a direction? Have humans already time travelled? Is the future all mapped out? Did time exist before the Big Bang? Does time exist at all? Why are our heads ageing faster than our feet? [source: Ri 2026, https://www.rigb.org/2026-christmas-lectures] (H)
- Announced demos and stories: audience member made a "time traveller" with a light and a chair on rails; a Christmas pudding blown up, then someone asked to rebuild it (arrow of time); sundials, water, fire and atomic clocks; Egyptian 24-hour day, Mesopotamian 60; Greenwich; French decimal time; GPS; Hafele-Keating; ghosts of Christmas Past, Present and Future plotted in the block universe; body clocks, ageing and time perception; pets; small animals in "slow motion". [source: Ri 2026, same URL] (H)
- Lecture 1: he swings from the theatre roof and smashes crystals to explore how we measure time. [source: QMUL, https://www.qmul.ac.uk/spcs/news-and-events/events/items/royal-institution-christmas-lectures-livestream-at-queen-mary.html] (H)
- His announced stance: quantum mechanics confirms that the arrow is "baked into the structure of our universe"; past travel is problematic "unless multiverses exist". That is **his argued position [D]**, not consensus. [source: Ri 2026] (H)
- Series facts: started by Faraday; broadcast every year since 1966. The Ri page calls them the first science programme on UK national TV, in 1936. [source: Ri lectures page] (H)
- Companion book: *On Time: The Physics That Makes the Universe Tick* (Princeton UP, 1 Sept 2026, 360 pp). It argues that time is real and its direction a basic feature of reality; frames time as three things: a label (quantum mechanics), a dimension (relativity), a direction (thermodynamics). [source: PUP, https://press.princeton.edu/books/hardcover/9780691267036/on-time] (H)
- Also: *The World According to Physics*, *Life on the Edge*, *Pathfinders*. [source: Ri profile, https://www.rigb.org/explore-science/explore/person/jim-al-khalili] (H)
- Note: episode titles "When is Now?" and "Is Time Travel Possible?" come from the user's BBC listing; I found no web page carrying them. (M)

---

## 1. FROM ABSOLUTE TIME TO EINSTEIN

**Before Einstein**
- Newton, *Principia* (1687), Scholium: "Absolute, true, and mathematical time, of itself, and from its own nature, flows equably without relation to anything external, and by another name is called duration." And: "All motions may be accelerated and retarded, but the flowing of absolute time is not liable to any change." (Motte 1729, rev. Cajori.) [source: SEP archive, https://plato.stanford.edu/archives/sum2006/entries/newton-stm/scholium.html] (H)
- Leibniz, third paper to Clarke (1716): "I hold Space to be something merely relative, as Time is; that I hold it to be an Order of Coexistences, as Time is an Order of Successions." [source: Newton Project, https://newtonproject.ox.ac.uk/view/texts/normalized/THEM00230] (H)
- Mach, *Science of Mechanics*: "It is utterly beyond our power to measure the changes of things by time. Quite the contrary, time is an abstraction, at which we arrive by means of the changes of things." Absolute time has "neither a practical nor a scientific value". [source: Internet Archive scan, p. 224, https://archive.org/details/sciencemechanic00machgoog] (H)

**Einstein 1905 [E]**
- He begins by asking what "time of an event" means: "That train arrives here at 7 o'clock" means that the watch hand pointing to 7 and the train's arrival "are simultaneous events". [source: 1905 paper, https://www.fourmilab.ch/etexts/einstein/specrel/www/] (H)
- Light clock: a pulse bounces between mirrors a distance L apart. At rest, half-tick t₀ = L/c. Seen moving at v, the light runs along the hypotenuse: (ct)² = L² + (vt)², so **t = t₀ / √(1 − v²/c²) = γ t₀**. Only Pythagoras plus "everyone measures the same c". [standard derivation] (H)
- Einstein's one wrong 1905 prediction: a clock at the equator should run slower than one at the pole. On the real Earth the equatorial bulge cancels it exactly: all sea-level clocks tick at the same rate. He could not know; general relativity came a decade later. (Some defend the sum as correct within special relativity alone.) [sources: 1905 paper, sec. 4; Harvey & Schucking, https://physicstoday.aip.org/features/a-small-puzzle-from-1905] (H)

**How much does speed slow time? [calc] (speed effect only; gravity ignored)** (H)

| Traveller | Speed | gamma | Slow by |
|---|---|---|---|
| Walker | 1.4 m/s | 1 + 1.1×10⁻¹⁷ | 0.34 ns per year |
| Car | 110 km/h | 1 + 5.2×10⁻¹⁵ | 0.16 µs per year |
| Airliner | 900 km/h | 1 + 3.5×10⁻¹³ | 30 ns per day |
| ISS | 7.66 km/s | 1 + 3.3×10⁻¹⁰ | 28 µs per day, 10.3 ms per year |
| Apollo 10 re-entry | 11.08 km/s | 1 + 6.8×10⁻¹⁰ | 59 µs per day |
| Parker Solar Probe, peak | 192 km/s (0.00064c) | 1 + 2.0×10⁻⁷ | 18 ms per day |
| 10% of c | 0.1c | 1.005 | 7 min 15 s per day |
| 50% of c | 0.5c | 1.155 | 1 h lasts 1 h 9 min |
| 86.6% of c | 0.866c | 2 | half speed |
| 99% of c | 0.99c | 7.09 | 1 yr = 7.1 yr |
| 99.9% of c | 0.999c | 22.4 | 1 yr = 22.4 yr |
| LHC proton (6.8 TeV) | c minus 2.9 m/s | 7,247 | 1 proton-day = 19.8 yr |
| Oh-My-God particle (3.2×10²⁰ eV, if a proton) | 1 - 4×10⁻²⁴ of c | 3.4×10¹¹ | crosses the Milky Way (100,000 ly) in 9 s of its own time |

- Parker speed: 192.22 km/s, 6,167,590 km from the Sun's surface, 24 Dec 2024. [source: Guinness, https://www.guinnessworldrecords.com/world-records/sun-closest-approach-by-spacecraft] (H) At that distance the Sun's gravity slows its clock by about another 19 ms per day [calc].
- Oh-My-God particle: 15 Oct 1991, Utah, (3.2 ± 0.9)×10²⁰ eV, about 51 J: a baseball at about 100 km/h. Second place: Amaterasu, 27 May 2021, about 2.4×10²⁰ eV. [source: Wikipedia, https://en.wikipedia.org/wiki/Oh-My-God_particle] (H; identity as a proton unknown)

**Muons: nature's falling clocks [E]**
- At rest a muon lives 2.2 µs on average. At 0.995c it would cover about 655 m; 10 km of atmosphere is 15 lifetimes, so only 2 in 10 million should survive. With gamma of 10, about 22% do. [calc] (H)
- Rossi & Hall 1941 (Denver / Echo Lake, Colorado): slower muons decayed about three times faster than more energetic ones, as relativity predicts. Proper lifetime 2.4 ± 0.3 µs. [source: doi 10.1103/PhysRev.59.223] (H)
- Frisch & Smith 1963: 563 muons per hour on Mount Washington (1,917 m); about 27 expected at sea level without dilation; about **412** arrived. Dilation factor 8.8 ± 0.8. [source: Wikipedia, https://en.wikipedia.org/wiki/Experimental_testing_of_time_dilation; doi 10.1119/1.1969508] (H)
- CERN storage ring 1977: gamma = 29.33 (0.9994c); lifetimes stretched to 64.419(58) µs (mu+) and 64.368(29) µs (mu-); agreement within 0.2% at 95% confidence. Accelerations of about 1×10¹⁸ g had no extra effect. [source: Bailey et al., doi 10.1038/268301a0; Wikipedia as above] (H)

**Twin "paradox" [E]**
- Langevin (1911) told it with a projectile, not twins: gamma = 100, traveller ages 2 years, Earth 200. Einstein called the result "peculiar"; Laue was apparently first to say "paradox". [source: Wikipedia, https://en.wikipedia.org/wiki/Twin_paradox] (H)
- Clean example: 4 light years out and back at 0.8c. Earth 10 yr, traveller 6 yr. [calc] (H)
- Why asymmetric: the stay-at-home follows the straight worldline between departure and reunion; the traveller's path is bent. **In spacetime the straight path is the longest in time.** Acceleration marks who turned round; it does not itself cause the gap (it can be removed with a three-clock relay). [source: same] (H)

**Hafele-Keating, October 1971 [E]** (four caesium clocks, airliners)

| | Eastward | Westward |
|---|---|---|
| Gravity (altitude) | +144 ± 14 ns | +179 ± 18 ns |
| Speed | -184 ± 18 ns | +96 ± 10 ns |
| **Predicted** | **-40 ± 23 ns** | **+275 ± 21 ns** |
| **Measured** | **-59 ± 10 ns** | **+273 ± 7 ns** |

[sources: Science 177, 166 and 168 (1972), doi 10.1126/science.177.4044.168; breakdown from https://en.wikipedia.org/wiki/Hafele%E2%80%93Keating_experiment] (H)
- East differs from west because the reference is the non-rotating frame: flying east adds to Earth's spin, flying west subtracts. (H)
- Cost: about $8,000, of which $7,600 was air tickets, including seats for "Mr. Clock". NPL's 1996 repeat (London-Washington): 39 ± 2 ns measured, 39.8 predicted. [source: same Wikipedia page] (M-H)
- Candour note: raw averages needed correction for each clock's drift before giving these figures. [source: Discover, https://www.discovermagazine.com/the-sciences/like-gps-thank-relativity] (M)

---

## 2. THE FOURTH DIMENSION

- Minkowski, Cologne, 21 Sept 1908. German: "Von Stund′ an sollen Raum für sich und Zeit für sich völlig zu Schatten herabsinken und nur noch eine Art Union der beiden soll Selbständigkeit bewahren." [source: de.wikisource, https://de.wikisource.org/wiki/Raum_und_Zeit_(Minkowski)] (H)
- Standard English (Perrett & Jeffery): "Henceforth space by itself, and time by itself, are doomed to fade away into mere shadows, and only a kind of union of the two will preserve an independent reality." [source: quoted in arXiv literature; variant translation at https://en.wikisource.org/wiki/Translation:Space_and_Time] (H for sense; wording varies by translator)
- Interval: s² = (c × time gap)² − (distance)². Observers disagree on time and on distance but all agree on s². Positive: one event can cause the other, and order is fixed. Negative: no signal links them, and **order depends on the observer**. Zero: light only. [standard] (H)
- Light cone (Eddington's phrasing): absolute past and absolute future are not separated by a thin "now" but by a wedge, the "Absolute Elsewhere": "the present (Now) is restricted to Here-Now." [source: Eddington 1928, pp. 48-49, https://archive.org/details/natureofphysical00eddi] (H)
- "Everybody travels through spacetime at c": true as geometry, since the four-velocity always has magnitude c. **Caveat:** this is built into the definition, applies to massive objects only (undefined for light), and is not a "speed through time". [source: https://en.wikipedia.org/wiki/Four-velocity] (H)

**Simultaneity: train and platform [E]**
- Lightning strikes both ends of a moving train, simultaneous for the platform. The passenger at mid-train moves toward the front flash, meets it first and, since light has the same speed for her too, concludes that the front strike happened first. Neither is wrong. (Einstein's 1916 popular book.) (H)
- Size of effect: disagreement = v × distance / c². (H)

**Andromeda argument (Rietdijk 1966, Putnam 1967, Penrose 1989) [D]**
- Two friends pass in the street, one walking towards Andromeda, one away. Their "nows" there differ by days. SEP example: 4 km/h each and 2×10¹⁹ km gives **5 3/4 days**. With 2.5 million ly and 1.4 m/s: 4.3 days each way, 8.5 days between them. [source: SEP, https://plato.stanford.edu/entries/spacetime-bebecome/; second figure calc] (H)
- Penrose's invasion: for one, the space fleet has launched; for the other, the decision has not been made. Neither can know: light needs 2.5 million years. [source: SEP, same] (H)
- Meaning is disputed. Stein, Savitt and others reply that the present is local, so there is no galaxy-wide "now" whose reality needs defending. [source: https://en.wikipedia.org/wiki/Rietdijk%E2%80%93Putnam_argument] (H)
- **Block universe** (all events equally real, no moving present) is an interpretation natural to relativity, not an experimental result. [D]

**Einstein's consolation**
- To Michele Besso's son Vero and sister Bice, Princeton, **21 March 1955**, four weeks before his own death: "Für uns gläubige Physiker hat die Scheidung zwischen Vergangenheit, Gegenwart und Zukunft nur die Bedeutung einer wenn auch hartnäckigen Illusion." Close English: "For us believing physicists, the separation between past, present and future has only the meaning of an illusion, albeit a tenacious one." [source: Quote Investigator, https://quoteinvestigator.com/2024/03/18/stubborn-illusion/] (H) The famous "stubbornly persistent illusion" is a freer translation. It is a condolence letter, not a physics paper.

**Bergson v. Einstein, Paris, 6 April 1922**
- At the Société française de philosophie. Einstein: "the time of the philosophers does not exist, there remains only a psychological time that differs from the physicist's." [source: Canales, https://dash.harvard.edu/handle/1/3210598] (H; French usually given as "Il n'y a donc pas un temps des philosophes": M)
- Bergson had come "to listen"; he accepted the physics and claimed lived duration for philosophy. He replied with *Durée et simultanéité* (1922). [source: https://en.wikipedia.org/wiki/Einstein%E2%80%93Bergson_debate] (H)
- At Einstein's Nobel presentation, Arrhenius said that Bergson had shown relativity to pertain "essentially to epistemology". The prize was for the photoelectric effect. [source: same] (H)

---

## 3. GRAVITY BENDS TIME

- Rule of thumb near Earth: rate gain = g h / c² = **1.1×10⁻¹⁶ per metre** of height. [calc] (H)

| Height | Clock gains |
|---|---|
| 1 mm (JILA) | 1.1×10⁻¹⁹ (measured in one atom cloud) |
| 33 cm (NIST) | about 90 ns per 79-year life |
| 1.7 m, head v. feet | 5.9 ns per year; 0.47 µs in 80 years |
| 22.5 m (Harvard) | 2.5×10⁻¹⁵; 78 ns per year |
| 450 m (Tokyo Skytree) | 4.26 ns per day |
| 8,849 m (Everest) | 83 ns per day; 30 µs per year |

[calc; experiments below] (H)
- **Pound-Rebka 1960**: gamma rays over 22.5 m in Harvard's Jefferson tower, through a helium-filled bag. Pound-Snider 1965: 0.9990 ± 0.0076 of the predicted value. [sources: doi 10.1103/PhysRevLett.4.337; doi 10.1103/PhysRev.140.B788] (H)
- **Gravity Probe A, 18 June 1976**: hydrogen maser lofted to 10,000 km; agreement to about 70 parts per million. [source: https://en.wikipedia.org/wiki/Gravity_Probe_A] (H)
- **NIST 2010**: two aluminium-ion clocks, one raised 33 cm. Also detected dilation at under 36 km/h. [source: https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal] (H)
- **Tokyo Skytree 2020**: two portable strontium lattice clocks, ground and 450 m deck; shift about 21.18 Hz on 429.228 THz = 4.26 ns per day [calc from cited frequencies]. [sources: doi 10.1038/s41566-020-0619-8; https://arxiv.org/abs/2502.06104] (H)
- **JILA 2022**: redshift resolved inside a single millimetre-scale strontium sample; uncertainty 7.6×10⁻²¹. [source: Bothwell et al., https://arxiv.org/abs/2109.12238] (H)

**GPS [E]**: satellites at 3.87 km/s, 20,200 km up.
- Gravity +45.8 µs per day; speed -7.2 µs per day; **net +38.6 µs per day** [calc; matches OSU's 45 - 7 = 38, https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html] (H)
- Fix: clocks set on the ground to 10.22999999543 MHz instead of 10.23 MHz. [source: Ashby, Living Rev. Relativ. 2003, https://pmc.ncbi.nlm.nih.gov/articles/PMC5253894/] (H)
- 38.6 µs x c = 11.6 km per day of accumulating range error if ignored. [calc] Caveat: much of a *common* clock error would cancel in a position fix, so "GPS would be 11 km wrong by tomorrow" is a simplification. (M)
- Crossover: circular orbits with radius 1.5 Earth radii (about 3,190 km up) tick at the ground rate. Lower: slower (ISS). Higher: faster (GPS). [calc] (H)

**Astronauts as time travellers** (net of both effects, 408 km: -24.5 µs per day) [calc, ± 5% for altitude]

| Person | Days | Younger by |
|---|---|---|
| 6-month crew | 183 | 4.5 ms |
| Scott Kelly, "year in space" | 340 | 8.3 ms |
| Sergei Krikalev | 803 | 20 ms |
| Gennady Padalka | 878.5 | 21.5 ms |
| **Oleg Kononenko (record)** | 1,111 | **27 ms** |

- Krikalev's 0.02 s is published. [source: FAI, https://www-2025.fai.org/node/24726] (H) Kononenko passed Padalka on 4 Feb 2024. [source: https://en.wikipedia.org/wiki/List_of_spaceflight_records] (H)
- Mark Kelly's joke: "I used to be just 6 minutes older, now I am 6 minutes and 5 milliseconds older." [source: Space.com, https://www.space.com/33411-astronaut-scott-kelly-relativity-twin-brother-ages.html] (H for quote; 5 ms fits six months, his full year gives about 8)

**Planets, Moon, stars**
- **Earth's centre is 2.5 years younger than its surface**; the Sun's by about 39,000 years. Feynman raised the idea in a lecture, printed as "one or two days"; it should have read years. Whether he or the transcribers slipped is unknown. [source: Uggerhøj, Mikkelsen & Faye 2016, https://arxiv.org/abs/1604.05507] (H; calculated, not measured)
- **Mars**: clocks run on average **477 µs per day** faster than on Earth's geoid, varying by 226 µs per day over a Martian year, with a further 40 µs modulation. [source: Ashby & Patla, https://arxiv.org/abs/2507.21388] (H) A 50-year-old Martian would be about 8.7 s "ahead". [calc]
- **Moon**: a surface clock gains **56.02 µs per day**. [source: Ashby & Patla 2024, https://arxiv.org/abs/2402.11150] (H) NASA quotes 58.7. [source: https://www.nasa.gov/communicating-with-missions/lunar-time/] The two agree: 58.7 leaves out the Moon's own gravity, which costs 2.7 µs per day. [calc] (H)
- **Lunar time status**: White House memo, April 2024, asked NASA to lead on Coordinated Lunar Time. IAU defined Lunar Coordinate Time (TCL) in 2024. **CGPM Resolution 6, October 2026**, backs work towards an international lunar reference scale traceable to UTC but leaves the choice of scale open. [sources: NASA above; https://doi.org/10.59161/CGPM2026RES6E] (H)
- Surface rate relative to far away [calc]: Earth loses 0.022 s per year; Sun 67 s per year; white dwarf about 54 min per year; neutron star (1.4 Suns, 12 km) about 19%. (H)

**Black holes [E as theory; interior untested]**
- Hovering clocks (non-rotating hole): at 2 horizon radii 1 h = 1.41 h far away; at 1.1 radii 3.3 h; at 1.01 radii 10 h; at the horizon the factor has no limit. [calc] (H)
- Seen from afar, an infalling clock slows, reddens and fades at the horizon. The faller crosses in finite time on her own watch and notices no local barrier. (H)
- Spaghettification depends on size [calc, 2 m astronaut]:

| Black hole | Horizon radius | Stretch at horizon | Longest possible time from horizon to centre |
|---|---|---|---|
| 10 Suns | 30 km | 21 million g | 0.15 ms |
| Sgr A* (4.3 million) | 12.7 million km | 0.0001 g | 67 s |
| M87* (6.5 billion) | 19 billion km | 5×10⁻¹¹ g | 28 h |

- **Interstellar's Miller's planet: 1 hour = 7 years, a factor of 61,362.** Nolan called it "non-negotiable". Thorne found it possible only if Gargantua (100 million Suns) spins within "about one part in 100 trillion" of the maximum. "Unlikely, but possible." [source: Thorne excerpt, https://www.space.com/28077-science-of-interstellar-book-excerpt.html] (H) Independent check: innermost stable orbit with spin 1 - 1.3×10⁻¹⁴ gives 61,900. [calc]
- Without such spin the lowest stable orbit gives only a factor of 1.41. [calc] (H)

---

## 4. WHEN IS NOW?

**You only ever see the past** [distances rounded; light times calc]

| Looking at | Light left |
|---|---|
| Your hand, 30 cm | 1 nanosecond ago |
| Someone across a 5 m room | 17 ns |
| Moon | 1.28 s |
| Sun | 8 min 19 s |
| Mars | 3 to 22 min |
| Neptune | about 4 h |
| Proxima Centauri | 4.25 yr |
| Galactic centre | about 26,700 yr |
| Andromeda | 2.5 million yr |
| MoM-z14 (record galaxy, z = 14.44) | about 13.5 billion yr; universe then 280 million yr old |
| Cosmic microwave background | about 13.8 billion yr; universe then about 380,000 yr old |

[source for MoM-z14: STScI, https://www.stsci.edu/contents/news-releases/2026/news-2026-107] (H; record may since have fallen). Look-back time is not today's distance: the edge of the observable universe is now about 46.5 billion ly away. (H)

**Three pictures of what exists [D]**
- **Presentism**: only present things exist. **Growing block**: past and present exist, future does not. **Eternalism**: all times exist. [source: SEP, https://plato.stanford.edu/entries/presentism/]
- PhilPapers 2020 survey: eternalism 40%, presentism 18%, growing block 17%, other 27% (N = 734). B-theory 38%, A-theory 27%. [source: https://survey2020.philpeople.org/survey/results/all] (H)
- **McTaggart 1908**: the *A series* runs past, present, future; the *B series* runs earlier to later. He argued that time needs the A series, that the A series is contradictory, and so: "I believe that time is unreal." [source: https://en.wikisource.org/wiki/The_Unreality_of_Time] (H)

**Why physics has no "now"**
- Equations relate one time to another; none contains a marker for the present. This was already true of Newton. (H)
- Carnap's report of a conversation: "Einstein said that the problem of the Now worried him seriously. He explained that the experience of the Now means something special for man, something essentially different from the past and the future, but that this important difference does not and cannot occur within physics. That this experience cannot be grasped by science seemed to him a matter of painful but inevitable resignation." [source: Carnap in Schilpp (ed.) 1963, pp. 37-38, quoted in Mermin, https://arxiv.org/abs/1312.7825] (H; **Carnap's words, not Einstein's**)
- Mermin's reply [D]: the mistake is leaving the experiencing subject out of science. [source: same]

---

## 5. THE ARROW

- The puzzle: basic laws run equally well backwards (small exception below), yet eggs never unbreak. [E]
- **Eddington coined it** in Gifford Lectures, January to March 1927, published 1928: "I shall use the phrase 'time's arrow' to express this one-way property of time which has no analogue in space." And: "The great thing about time is that it goes on." [source: *Nature of the Physical World*, pp. 68-69, https://archive.org/details/natureofphysical00eddi] (H)
- Same book, p. 74: "if your theory is found to be against the second law of thermodynamics I can give you no hope; there is nothing for it but to collapse in deepest humiliation." (H)
- **S = k log W**: entropy counts the microscopic arrangements W that look the same from outside. It is on Boltzmann's tombstone, though "he never actually wrote this formula down"; Planck gave it this form. [source: SEP, https://plato.stanford.edu/entries/statphys-Boltzmann/; Planck attribution M] (H)

**Not forbidden, just outnumbered [calc]**
- 100 coins: 1.0×10²⁹ ways to get exactly 50 heads, one way to get 100. Between 40 and 60 heads: 96.5% of throws. All heads: 1 in 1.3×10³⁰; at one throw per second, 4×10²² years, or 3 trillion ages of the universe. (H)
- All the air in a 30 m³ room gathering in one half: about 1 in 10^(2.3 × 10²⁶). (H)
- An egg (60 g) falls 1 m and its 0.6 J turns to heat; odds of that heat spontaneously lifting it again: about 1 in 10^(6 × 10¹⁹), before counting the reassembly. (H, order of magnitude)
- A 20 g ice cube unmelting in a warm room: about 1 in 10^(5 × 10²²). (H)

**The objections that made it deep**
- **Loschmidt 1876 (reversibility)**: reverse every velocity and entropy falls. **Zermelo 1896 (recurrence)**: a closed system eventually returns near its start. [source: SEP Boltzmann] (H)
- So statistics alone predicts higher entropy in *both* directions. The missing piece is a boundary condition: the **Past Hypothesis** (Albert's name, 2000), that the universe began with extraordinarily low entropy. Whether that itself needs explaining is disputed [D]. [source: SEP, https://plato.stanford.edu/entries/time-thermo/] (H)
- Penrose's estimate: one part in **10^(10^123)**; the exponent itself has 124 digits. Assumptions disputed. [source: Penrose 1989; discussed in https://arxiv.org/abs/cond-mat/0105242] (M-H)
- Entropy today: about 3.1×10¹⁰⁴ k in the observable universe, mostly supermassive black holes. [source: Egan & Lineweaver, https://arxiv.org/abs/0909.3983] (H)
- **Boltzmann brains [S]**: if our order were a chance fluctuation, a lone brain with false memories would be far likelier than a universe. Physicists use this as a warning sign for a theory, not a prediction. Eddington made the core point in 1931. [source: https://en.wikipedia.org/wiki/Boltzmann_brain] (H)

**Maxwell's demon**: sorts fast from slow molecules and seems to beat the second law. Landauer: erasing one bit costs at least kT ln 2 = 2.9×10⁻²¹ J at 300 K. Measured by Bérut et al. 2012. [source: doi 10.1038/nature10872] (H) Whether Landauer fully exorcises the demon is still argued. [D]

**Life**: "What an organism feeds upon is negative entropy." (Schrödinger 1944, ch. 6; he added that an organism succeeds in "freeing itself from all the entropy it cannot help producing while alive".) [source: https://asignaturas.df.uba.ar/f4-giribet/wp-content/uploads/sites/120/2026/06/life.pdf] (H) Earth receives sunlight and re-emits about 20 times as many cooler photons: we live on sunlight's low entropy, not simply its energy. [source: https://arxiv.org/abs/1601.02897] (H)

**The arrows**: thermodynamic (entropy grows); psychological (we remember the past); causal (causes precede effects); radiative (waves spread outward); cosmological (space expands); quantum (measurement outcomes, interpretation-dependent); weak-force (tiny). How far the others reduce to the first is open. [D]

**The laws' small exception: T violation [E]**
- CPLEAR (CERN) 1998: antikaon-to-kaon change more likely than its reverse; asymmetry (6.6 ± 1.3 ± 1.0)×10⁻³. "Direct" was contested. [source: https://arxiv.org/abs/hep-ph/9812326] (H)
- BaBar 2012: 468 million B-meson pairs, "first direct observation of T violation through the exchange of initial and final states". [source: https://arxiv.org/abs/1207.5832] (H)
- It does **not** explain eggs: too small, too rare, and the wrong kind of asymmetry. (H)

**Laboratory arrows, 2019-2026** (none is time travel)
- **IBM, Lesovik 2019**: an algorithm returned qubits to their earlier state: 85% success with two qubits, about 50% with three. Natural odds: watch 10 billion fresh electrons every second for 13.7 billion years and one would reverse, by a ten-billionth of a second. [sources: https://arxiv.org/abs/1712.10057; https://www.eurekalert.org/news-releases/469186] (H)
- **Micadei 2019**: heat flowed from cold to hot between two *quantum-correlated* nuclear spins, paid for by using up the correlation. [source: https://arxiv.org/abs/1711.03323] (H)
- **"Negative time", Toronto**: photons crossing cold rubidium gave mean atomic excitation times from -0.82 ± 0.31 to +0.54 ± 0.28 of a reference value. Preprint 2024; **PRL, 13 April 2026**, with the soberer title "negative weak values". No signal beats light; nothing goes back in time. [source: https://arxiv.org/abs/2409.03680, doi 10.1103/gjfq-k9dv] (H for data; meaning D)
- **Clocks cost entropy**: in a vibrating-membrane clock, accuracy rose linearly with entropy per tick (Pearson 2021). [source: https://arxiv.org/abs/2006.08670] (H) Theory 2025: a quantum clock could gain precision *exponentially* with entropy (Meier). [source: https://arxiv.org/abs/2407.07948] (H as theory) Experiment 2025: **reading** a quantum clock dwarfs running it, by about a billion times (Wadhia). [source: https://arxiv.org/abs/2502.00096] (M-H; a 2026 comment disputes it, https://arxiv.org/abs/2605.21833)

---

## 6. QUANTUM TIME

- **Parameter v. operator [E]**: in quantum mechanics position and energy are measurable quantities; time is the external label. In general relativity time is part of a dynamic spacetime. That clash is the **problem of time**. [source: SEP, https://plato.stanford.edu/entries/quantum-gravity/] (H)
- **Wheeler-DeWitt equation (1967)**: a quantum equation for the whole universe in which no time variable appears. Status: formal framework, no accepted complete theory. [S/D] [source: same]
- **Page & Wootters 1983**: a universe can be static overall while its parts, entangled, change relative to an internal clock. "Evolution without evolution." [source: doi 10.1103/PhysRevD.27.2885] (H as proposal)
- **Moreva 2014**: two entangled photons, one used as clock. An "internal" observer sees change; an "external" one can show that the pair is static. An *illustration*, not proof about the universe. [source: https://arxiv.org/abs/1310.4691] (H)
- **Coppo et al. 2024**: theoretical version with a magnetic clock and an oscillator; ordinary classical time appears when the clock is macroscopic. [source: https://arxiv.org/abs/2310.13386] (H)
- **Barontini 2026 (Birmingham)**: 24,000 ultracold atoms split into observed and unobserved regions; an "entropic time" built from inside ordered events correctly and stalled when the distribution stopped changing. An analogue, not quantum gravity. [sources: doi 10.1103/1h9j-df4k; https://www.birmingham.ac.uk/news/2026/scientist-creates-miniuniverse-to-measure-time-without-a-clock] (H)
- **Rovelli**: *relational*: only variables changing relative to one another. **Thermal time** (Connes & Rovelli 1994): the flow is set by a system's statistical state. [S] [source: https://arxiv.org/abs/gr-qc/9406019] (H)
- **Granular time [S]**: loop quantum gravity suggests discrete geometry near the Planck scale (5.4×10⁻⁴⁴ s). No evidence. LHAASO's burst GRB 221009A shows no energy-dependent light speed, pushing the simplest such effect beyond 10 Planck energies. [source: https://arxiv.org/abs/2402.06009] (H)
- **Time crystals [E]**: proposed by Wilczek 2012; ruled out in equilibrium (Watanabe & Oshikawa); realised in *driven* systems in 2017 (trapped ions; diamond); on Google's processor 2021. In 2025 a liquid-crystal version could be seen under a microscope. They repeat at a rhythm of their own; no energy can be extracted. [sources: https://arxiv.org/abs/1202.2539; https://arxiv.org/abs/1410.2143; https://arxiv.org/abs/1609.08684; https://arxiv.org/abs/2107.13571; doi 10.1038/s41563-025-02344-1] (H)
- **Delayed choice, Jacques 2007**: whether to test "wave" or "particle" was chosen randomly after each photon entered the apparatus. Interference visibility 94%, or path known with under 1% error. It does **not** show the present changing the past; it undermines the idea that the photon had already picked a definite story. [source: https://arxiv.org/abs/quant-ph/0610241] (H)
- **Superposed order (quantum switch)**: A-before-B and B-before-A at once. Vienna 2017: nearly 7 sigma, with device assumptions. 2026: first violations of a Bell-like test for causal order; loopholes remain. [sources: https://arxiv.org/abs/1608.01683; https://arxiv.org/abs/2506.20516; https://arxiv.org/abs/2506.16949] (H; whether photonic switches are true indefinite order: D)
- **How long does tunnelling take?** Depends on what "how long" means. Helium: under 34 attoseconds (Eckle 2008). Rubidium atoms through a 1.3 µm light barrier: about 0.6 ms (Ramos 2020). [sources: doi 10.1126/science.1163439; https://arxiv.org/abs/1907.13523] (H)
- **Kletetschka's 3-D time (2025) [S, fringe]**: claims three time dimensions generate space and particle masses. The author is a geophysicist; the journal is low-impact; his own university added a note that the theory had not appeared in leading journals or been independently verified. Mention only as a cautionary example, or omit. [sources: doi 10.1142/S2424942425500045; https://futurism.com/three-dimensional-time-space-theory] (H on status)

---

## 7. TIME TRAVEL

SEP's working definition (David Lewis, 1976): "a discrepancy between time and time", when a traveller's *personal* time differs from *external* time. [source: https://plato.stanford.edu/entries/time-travel/] (H)

### 7a. Forward: allowed, demonstrated, expensive [E]

**A ship at constant 1 g, turning over halfway to stop** [calc: τ = (2c/g) arccosh(1 + gd/2c²); agrees with Baez FAQ, https://math.ucr.edu/home/baez/physics/Relativity/SR/Rocket/rocket.html] (H)

| Destination | Distance (ly) | Ship time | Earth time | Peak gamma |
|---|---|---|---|---|
| Proxima Centauri | 4.25 | 3.5 yr | 5.9 yr | 3.2 |
| TRAPPIST-1 | 40.7 | 7.3 yr | 42.6 yr | 22 |
| Galactic centre | 26,700 | 19.8 yr | 26,702 yr | 13,800 |
| Across the Milky Way | 100,000 | 22.4 yr | 100,002 yr | 51,600 |
| Andromeda | 2.5 million | 28.6 yr | 2.5 million yr | 1.3 million |
| "Edge", static universe | 46.5 billion | 47.7 yr | 46.5 billion yr | 24 billion |

- The last row is only a thought experiment: expansion puts anything beyond about 16 billion ly permanently out of reach. [source: https://en.wikipedia.org/wiki/Cosmological_horizon] (H)
- Round trips (four legs): 10 ship years = 25 on Earth; 20 = 338; 30 = 4,463; 40 = about 59,000. [calc] (H)
- Price: even a perfect photon rocket needs 39 kg at launch per kg delivered to Proxima; 760 million to the galactic centre. [calc] (H)

### 7b. Backward: what the equations say

| Idea | Requires | Problem |
|---|---|---|
| **Gödel 1949** rotating universe | whole cosmos rotating | ours shows no such rotation |
| **van Stockum 1936-37 / Tipler 1974** cylinder | infinitely long, fast-spinning | finite versions need negative energy (Hawking 1992) |
| **Kerr** interior | falling into a spinning hole | inner horizon unstable ("mass inflation") |
| **Gott 1991** | two infinite cosmic strings passing near c | none ever seen; finite loops may collapse |
| **Morris-Thorne-Yurtsever 1988** wormhole | negative energy; one mouth taken on a fast trip | no known way to make or hold one open |
| **Alcubierre 1994** warp | negative energy | about -6×10⁶² kg for a 100 m bubble at c, some ten billion times the visible universe's mass |

[sources: Gödel, doi 10.1103/RevModPhys.21.447; Tipler, doi 10.1103/PhysRevD.9.2203; Hamilton & Avelino, https://arxiv.org/abs/0811.1926; Gott, doi 10.1103/PhysRevLett.66.1126; MTY, doi 10.1103/PhysRevLett.61.1446; Pfenning & Ford, https://arxiv.org/abs/gr-qc/9702026] (H)

- **Gödel's present** for Einstein's 70th-birthday volume. Einstein: "It will be interesting to weigh whether these are not to be excluded on physical grounds." [source: quoted by Gleick, https://nautil.us/a-nonlinear-history-of-time-travel-236118] (H)
- **Wormhole recipe**: open it, send one mouth on a near-light trip, bring it back younger. **You can never go back before the machine was made**, one answer to "where are the tourists?" [source: https://en.wikipedia.org/wiki/Wormhole] (H)
- **Contact**: Sagan asked Thorne how his heroine could reach Vega, 25 ly away; he had considered a black hole and Thorne proposed a wormhole. A favour for a novel (1985) became the 1988 papers. [source: https://nautil.us/a-surprising-side-of-carl-sagan-238509] (H)
- **Negative energy** does exist in tiny amounts (Casimir effect), but quantum theory limits how much and how long. [source: Wormhole, as above] (H)
- Warp budgets have shrunk: "a few solar masses" (Van Den Broeck 1999). Positive-energy designs (Bobrick & Martire 2021) stay **slower than light**. [sources: https://arxiv.org/abs/gr-qc/9905084; https://arxiv.org/abs/2102.06824] (H)
- **Mallett's light ring [S, criticised]**: Olum & Everett found that its time loops would lie further out than the visible universe's radius "by an immense factor". [source: https://arxiv.org/abs/gr-qc/0410078] (H)
- **Sycamore "wormhole" (Nature 2022) [D]**: a quantum simulation inspired by a wormhole's mathematics; no rift in space. Critics found that the simplified model lacked the claimed gravitational behaviour. [sources: doi 10.1038/s41586-022-05424-3; https://arxiv.org/abs/2302.07897] (H)

**Is it forbidden?**
- **Hawking 1992**, chronology protection: "It seems there is a chronology protection agency, which prevents the appearance of closed timelike curves and so makes the universe safe for historians." And: "There is also strong experimental evidence in favor of the conjecture from the fact that we have not been invaded by hordes of tourists from the future." [source: scan, https://lweb.cfa.harvard.edu/~loeb/Hawking_C.pdf] (H) A conjecture still; a verdict needs quantum gravity.
- **The party**: 28 June 2009, 12:00 UT (1 pm in Cambridge), Gonville & Caius College, 52 deg 12' 21" N, 0 deg 7' 4.7" E; champagne, balloons, nibbles; invitations issued only afterwards. Nobody came. Letterpress invitations (run of 100) were printed in 2013. [sources: https://en.wikipedia.org/wiki/Hawking%27s_time_traveller_party; Science Museum, https://collection.sciencemuseumgroup.org.uk/objects/co8863710/time-travellers-invitation] (H)
- Sequel: the 2018 ballot for his memorial service accepted birth dates up to 31 December 2038. [source: same Wikipedia page] (H)

**Ways out of paradox**
- **Self-consistency (Novikov; Friedman et al. 1990)**: "the only solutions to the laws of physics that can occur locally in the real Universe are those which are globally self-consistent." You may visit, never change. [source: https://en.wikipedia.org/wiki/Novikov_self-consistency_principle; doi 10.1103/PhysRevD.42.1915] (H)
- **Billiards (Echeverria, Klinkhammer & Thorne 1991)**: Polchinski asked about a ball that knocks its earlier self off course. They found not zero consistent solutions but *infinitely many*, e.g. a glancing blow that causes itself. The trouble is not paradox but too many futures. [source: doi 10.1103/PhysRevD.44.1077] (H)
- **Deutsch 1991**: quantum mechanics near time loops always has a consistent solution, at the price of violating unitarity and allowing cloning. [source: doi 10.1103/PhysRevD.44.3197] (H as theory)
- **Tobar & Costa 2020**: mathematically, free local choices and time loops can coexist. Stop patient zero, and "you would catch the virus and become patient zero, or someone else would." Shows consistency, not possibility. [sources: https://arxiv.org/abs/2001.02511; https://news.uq.edu.au/2020-09-24-young-physicist-squares-numbers-time-travel] (H)

**Paradox catalogue**

| Paradox | Question | Usual exits |
|---|---|---|
| Grandfather | Prevent your own birth? | self-consistency; branching; no travel |
| Bootstrap | You give Shakespeare his plays: who wrote them? | logically consistent, but information from nowhere |
| Predestination | Trying to stop an event causes it | the fixed loop |
| Polchinski's ball | Paradox without free will | infinitely many glancing solutions |
| "Where are they?" | Why no tourists? | impossible; not before the first machine; never built |

### 7c. Fiction's laboratories

| Work | Model of time |
|---|---|
| Mitchell, "The Clock That Went Backward" (*The Sun*, New York, 18 Sept 1881) | backward-running clock; past visited and shaped from the future |
| Gaspar, *El anacronópete* (Barcelona, 1887) | seemingly the first engineered time machine, a sealed ark |
| Twain, *A Connecticut Yankee* (1889) | blow to the head; tries to remake the past |
| Wells, *The Time Machine* (1895) | time as fourth dimension; mostly forward |
| Heinlein, "-All You Zombies-" (1959; written in one day, 11 July 1958) | single closed loop; hero is own mother and father |
| Marker, *La Jetée* (1962) | fixed loop; he witnesses his own death as a child |
| *Back to the Future* (1985) | one rewritable timeline |
| *Primer* (2004) | box cannot go back before it was switched on, as with a wormhole |
| *Interstellar* (2014) | real dilation, then a self-consistent loop |
| Chiang (1998) / *Arrival* (2016) | block universe: remembering the future, not travelling |
| *Dark* (2017-20) | bootstrap loops, then an escape via another world |

[sources: https://en.wikipedia.org/wiki/The_Clock_that_Went_Backward; https://www.sf-encyclopedia.com/entry/gaspar_enrique; other titles' Wikipedia pages] (H for dates; model labels are my reading)
- Wells had time as a dimension 13 years before Minkowski: "There is no difference between Time and any of the three dimensions of Space except that our consciousness moves along it." [source: https://www.gutenberg.org/ebooks/35] (H)

---

## 8. TEN SURPRISING TRUE FACTS
1. Earth's centre is about 2.5 years younger than its surface; the version printed in Feynman's lectures said a day or two. (sec. 3)
2. Einstein's 1905 relativity paper contains a wrong prediction about clocks at the equator. (sec. 1)
3. An atomic clock had its own airline seat as "Mr. Clock". (sec. 1)
4. The straightest path through spacetime takes the *longest* time: the stay-at-home ages most. (sec. 1)
5. A cosmic-ray proton could cross the Galaxy in 9 seconds of its own time. (sec. 1)
6. Two strangers passing on a pavement disagree by days about what is happening "now" in Andromeda. (sec. 2)
7. Falling into the Milky Way's central black hole, you would cross the horizon unstretched and have about a minute left. (sec. 3)
8. With 1 g of thrust you could reach Andromeda within one adult lifetime, and find Earth 2.5 million years older. (sec. 7)
9. Fiction's first engineered time machine seems to be by a Spanish diplomat, eight years before Wells's novel. (sec. 7)
10. Reading a tiny quantum clock can cost a billion times more entropy than running it. (sec. 5)

---

## 9. QUOTATIONS READY TO PRINT
Newton, Leibniz and Mach (sec. 1); Minkowski, Einstein to the Bessos, Einstein to Bergson (sec. 2); McTaggart, Einstein via Carnap (sec. 4); Eddington x3, Schrödinger (sec. 5); Hawking x2, Wells (sec. 7). All H unless marked. Check permissions for modern translations (Cajori's 1934 revision, Perrett & Jeffery 1923); Motte 1729 is free.
- Bonus: "'Time,' he said, 'is what keeps everything from happening at once.'" Ray Cummings, "The Girl in the Golden Atom", *All-Story Weekly*, March 1919. Not Einstein, not Wheeler. [source: https://quoteinvestigator.com/2019/07/06/time/] (H)

---

## 10. MYTHS & TRAPS
- **"We move through time at the speed of light."** A picture, not a measurement; see sec. 2.
- **"Moving clocks run slow" as damage or illusion.** Neither: each inertial observer finds the other's clock slow, and both are right, until one turns round.
- **"The twin paradox needs general relativity / acceleration causes it."** False; the path's length in spacetime decides.
- **"Time stops for light."** A photon has no rest frame. Safer: no proper time elapses along a light ray.
- **"Relativity says everything is relative."** The interval, light speed and causal order are absolute.
- **"Relativity proves the block universe."** It removes a universal present; the metaphysics is argued.
- **"Einstein proved time is an illusion."** He consoled a bereaved family; he also said that the Now troubled him.
- **"Entropy is disorder."** A leaky metaphor; prefer "number of ways" or "energy spreading". [source: Styer, https://isis2.cc.oberlin.edu/physics/dstyer/entropy/EntropyAsDisorder.pdf]
- **"Entropy can never decrease."** Locally it does constantly (fridges, embryos), at a larger cost elsewhere.
- **"Entropy makes time flow."** It gives time a direction; whether anything "flows" is a separate question.
- **"Planck time is the shortest possible time."** Only the scale where known theories fail.
- **"Scientists reversed time / found negative time / made a wormhole."** Headlines from 2019, 2024 and 2022. See secs 5 and 7.
- **"Time crystals are perpetual motion."** They are driven, or yield no work.
- **"Near a black hole you would feel time slow."** Never: your own second always feels like a second.
- **"Astronauts age faster or slower?"** Slower in low orbit (speed wins); faster above about 3,200 km (gravity wins).
- **"Hafele-Keating was super-precise."** It was a roughly 10% test; optical clocks today are vastly better.

---

## 11. SOURCES
*Consulted as full text, abstract or index record; paywalled papers were checked via abstract or arXiv version.*

**Primary, historical**
- Newton, *Principia*, Scholium (1687; Motte/Cajori). https://plato.stanford.edu/archives/sum2006/entries/newton-stm/scholium.html
- Leibniz, Third Paper to Clarke (1716). https://newtonproject.ox.ac.uk/view/texts/normalized/THEM00230
- E. Mach, *The Science of Mechanics* (English edn). https://archive.org/details/sciencemechanic00machgoog
- H. G. Wells, *The Time Machine* (1895). https://www.gutenberg.org/ebooks/35
- A. Einstein, "On the Electrodynamics of Moving Bodies" (1905). https://www.fourmilab.ch/etexts/einstein/specrel/www/
- H. Minkowski, "Raum und Zeit" (1908/09). https://de.wikisource.org/wiki/Raum_und_Zeit_(Minkowski)
- J. M. E. McTaggart, "The Unreality of Time", *Mind* (1908). https://en.wikisource.org/wiki/The_Unreality_of_Time
- A. S. Eddington, *The Nature of the Physical World* (1928). https://archive.org/details/natureofphysical00eddi
- E. Schrödinger, *What Is Life?* (1944). URL in sec. 5
- K. Gödel, *Rev. Mod. Phys.* 21, 447 (1949). doi 10.1103/RevModPhys.21.447

**Relativity experiments**
- Rossi & Hall 1941, doi 10.1103/PhysRev.59.223; Frisch & Smith 1963, doi 10.1119/1.1969508; Bailey et al. 1977, doi 10.1038/268301a0
- Hafele & Keating 1972, doi 10.1126/science.177.4044.166 and .168
- Pound & Rebka 1960, doi 10.1103/PhysRevLett.4.337; Pound & Snider 1965, doi 10.1103/PhysRev.140.B788
- Chou et al. 2010, doi 10.1126/science.1192720; Takamoto et al. 2020, doi 10.1038/s41566-020-0619-8; Bothwell et al. 2022, doi 10.1038/s41586-021-04349-7
- N. Ashby, "Relativity in the Global Positioning System" (2003), doi 10.12942/lrr-2003-1
- Uggerhøj et al. 2016, doi 10.1088/0143-0807/37/3/035602; Ashby & Patla (Moon 2024, Mars 2025), arXiv 2402.11150, 2507.21388
- Harvey & Schucking, "A Small Puzzle from 1905", *Physics Today* (2005). CGPM Resolution 6 (2026), doi 10.59161/CGPM2026RES6E

**Philosophy and history**
- SEP: "Being and Becoming in Modern Physics"; "Presentism"; "Thermodynamic Asymmetry in Time"; "Boltzmann's Work in Statistical Physics"; "Quantum Gravity"; "Time Travel"; "Time Machines". https://plato.stanford.edu
- J. Canales, "Einstein, Bergson, and the Experiment that Failed" (2005). https://dash.harvard.edu/handle/1/3210598; also *The Physicist and the Philosopher* (Princeton, 2015)
- N. D. Mermin, "QBism as CBism" (2013). arXiv 1312.7825
- PhilPapers Survey 2020. https://survey2020.philpeople.org

**Arrow and quantum**
- CPLEAR 1998, *Phys. Lett. B* 444, 43; BaBar 2012, doi 10.1103/PhysRevLett.109.211801
- Bérut et al. 2012, doi 10.1038/nature10872; Egan & Lineweaver, arXiv 0909.3983
- Lesovik 2019, doi 10.1038/s41598-019-40765-6; Micadei 2019, doi 10.1038/s41467-019-10333-7; Angulo 2026, doi 10.1103/gjfq-k9dv
- Pearson 2021, doi 10.1103/PhysRevX.11.021029; Meier 2025, doi 10.1038/s41567-025-02929-2; Wadhia 2025, doi 10.1103/5rtj-djfk
- Page & Wootters 1983, doi 10.1103/PhysRevD.27.2885; Moreva 2014, doi 10.1103/PhysRevA.89.052122; Coppo 2024, doi 10.1103/PhysRevA.109.052212; Barontini 2026, doi 10.1103/1h9j-df4k
- Connes & Rovelli 1994, arXiv gr-qc/9406019; LHAASO 2024, arXiv 2402.06009
- Wilczek 2012, doi 10.1103/PhysRevLett.109.160401; Mi et al. (Google) 2021, doi 10.1038/s41586-021-04257-w; Zhao & Smalyukh 2025, doi 10.1038/s41563-025-02344-1
- Jacques 2007, doi 10.1126/science.1136303; Rubino 2017, doi 10.1126/sciadv.1602589; Eckle 2008, doi 10.1126/science.1163439; Ramos 2020, doi 10.1038/s41586-020-2490-7

**Time travel**
- Tipler 1974; MTY 1988; Friedman 1990; Gott 1991; Echeverria 1991; Deutsch 1991; Hawking 1992: DOIs in sec. 7, Hawking doi 10.1103/PhysRevD.46.603
- Alcubierre 1994, arXiv gr-qc/0009013; Pfenning & Ford 1997, arXiv gr-qc/9702026; Van Den Broeck 1999, arXiv gr-qc/9905084; Bobrick & Martire 2021, arXiv 2102.06824
- Olum & Everett 2004, arXiv gr-qc/0410078; Tobar & Costa 2020, doi 10.1088/1361-6382/aba4bc
- Jafferis et al. 2022, doi 10.1038/s41586-022-05424-3; Kobrin et al. 2023, arXiv 2302.07897
- K. Thorne, *The Science of Interstellar* (2014) and *Black Holes and Time Warps* (1994)

**Known gaps**: (1) Penrose's 10^(10^123) and the Contact anecdote were checked in secondary sources, not the books. (2) The Perrett & Jeffery Minkowski wording was checked in quotation only. (3) Carnap's text was checked through Mermin's quotation. (4) Al-Khalili's broadcasts themselves were not viewed.
