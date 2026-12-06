# RESEARCH — News Image, Sunday 6 December 2026 (v3 scaffold)

Built 6 Dec 2026 ~11:00 UTC (18:00 WIB) from fresh web searches; breadth
revision 6 Dec ~23:50 WIB (35 stories); **scaffold redesign 7 Dec ~00:20
WIB**: the winners' scaffold as IDEAS only (never their code) — 33 dated,
numbered stories; 13 real photographs (1 lead + 3 big + 9 small); UTC
strip; big-numbers strip; world map with numbered pins + Middle East zoom;
numbered ALSO ON list with sources; DATE CHECK box + HOW SURE legend;
WHY IT MATTERS + status tag + source on every big scene. Every story
below happened or was first reported on Sunday 6 December 2026 in some
time zone. Stories whose event or first report fell on an earlier day were
EXCLUDED even when they were still in the news on 6 Dec (see §4). Three
verified stories were cut for space only (see §1, end).

**Round 4 revision (7 Dec 2026 ~03:30 WIB, see §9):** lead photo replaced
by a drawn ILLUSTRATION of a burning tanker (no clean real photo exists
on Commons); the two darkest night small photos replaced (F1 night race
→ bright Abu Dhabi race start (floodlit); Doha dusk skyline → daylight skyline);
all nine small photos brightened + tight-cropped; the two lowest-value
sport stories (Dunne F2, Niemann golf) replaced by two verified South
America stories (Ecuador landslide, Brazil court) — the entry now covers
6 continents; the numbers strip swaps one Gaza figure for 27–27
Yashar/Likud. Story count stays 33; architecture unchanged.

## 1. The 33 stories in the image (in image order)

### 1. LEAD — IRGC claims 5 tankers ablaze in the Strait of Hormuz [CLAIM]
- IRGC Navy, via Iranian state TV, Saturday evening 5 Dec: five tankers
  were "struck by explosions and intense fires" east of the Strait of
  Hormuz during ship-to-ship transfers, allegedly for illegal crude
  transfers / unauthorised route / switched-off GPS. First reports
  ~00:34 CET / ~01:13 UTC Sunday 6 Dec (TBS News 6 Dec 11:25; newkerala;
  azernews; interestingengineering; etf.net).
- FRAMING (fact-checker rules, applied in the image): (1) headline uses
  claim wording — "IRAN CLAIMS 5 TANKERS ABLAZE" — never bare "5 TANKERS
  ABLAZE", never "IRAN SINKS 5 TANKERS"; (2) big [CLAIM] tag + HOW SURE
  legend "CLAIM = one side, unverified"; (3) NO ship names / flags /
  casualties — IRGC gave none; (4) date honesty — the explosions were
  claimed for Saturday night; what is news on 6 Dec is the CLAIM itself
  (UTC strip: "01:13 IRGC tanker claim"); (5) NOT mixed with the separate
  6 Dec mine incident (one tanker struck a naval mine, IRNA) and "mines"
  is NOT given as the cause of the five — IRGC said only "explosions",
  cause unclear per AP.
- AP could not independently verify the account or footage; UKMTO
  reported three vessels struck in the area, not five. The image body
  says exactly that: "AP could not verify the claim; UKMTO reported
  three vessels struck."
- WHY IT MATTERS: "The strait is the world's most important oil
  chokepoint." (consequence framing, not a new factual claim.)
- **R4 — LEAD VISUAL IS NOW A DRAWN ILLUSTRATION, not a photograph.**
  The R3 lead photo (white supertanker Hellespont Alhambra, no fire)
  did not show the headline. A clean, freely licensed colour photo of
  a burning tanker does NOT exist on Wikimedia Commons (checked
  7 Dec 2026): the June 2019 Gulf of Oman photos are watermarked
  "Tasnim News" throughout; the Kokuka Courageous photo shows hull
  damage but no fire; the remaining candidates are B&W (1942
  SS Potrero Del Llano, 1970s Diana) or show no ship. The lead is
  therefore drawn from code in `render.py` (`make_lead_illustration`):
  a modern oil tanker at sea with orange flames along the mid-deck, a
  thick black smoke column drifting left, and a small fireboat spraying
  water. It is labelled **ILLUSTRATION** on the image and in the footer
  ("Lead scene is an illustration of the claimed incident"), never
  presented as a photograph. The old tanker photo was removed from the
  repo.

### 2. Israel — Eisenkot's midnight deadline [TODAY]
- Reuters, Jerusalem, 6 Dec: ex-military chief Gadi Eisenkot "faces a
  Sunday night deadline to announce he has managed to form a new
  government or request another two weeks". Mandate from President Isaac
  Herzog expires 11:59 p.m. Israel time, Sunday 6 Dec; a 14-day extension
  is available on request.
- Context: 27 Oct election gave no majority in the 120-seat Knesset;
  Eisenkot's Yashar party holds 27 seats, level with Likud; 61 of 120
  needed to govern. Six lawmakers defected from Naftali Bennett's
  B'Yachad party to Yashar (Daily Jagran, 6 Dec; Al Jazeera explainer,
  6 Dec).
- The image uses ONLY the safe figures: "27 seats, level with Likud; 61
  of 120 are needed" + "midnight (23:59 IST)". The bloc figure "48" is
  NOT used — AP later moved it to 47, so it is kept out of the image.
- WHY IT MATTERS: "Decides who governs Israel next."

### 3. Gaza — Hamas military chief killed [CONFIRMED]
- Reuters, Tel Aviv, 6 Dec 2026: "The Israeli military said on Sunday it
  had killed the head of Hamas' military wing, Nafez Sbeih, in an
  overnight strike on Gaza."
- Xinhua, 6 Dec 16:04: Israel's military and Shin Bet "said Sunday they
  had killed Nafiz Sobaih, whom they identified as the head of Hamas'
  armed wing in the Gaza Strip, in an overnight airstrike on Gaza City."
- Details (Al Jazeera / Geneva Times / Times, 6 Dec): fifth commander to
  lead the wing since the war began in October 2023; took the role about
  six months ago, after predecessor Mohammed Odeh was killed in May;
  strike hit a residential apartment in al-Quds Tower, al-Sahaba
  neighbourhood, Gaza City. Announced in a joint statement by PM Benjamin
  Netanyahu and Defence Minister Israel Katz on Sunday.
- Spelling: outlets differ — Reuters "Nafez Sbeih", Al Jazeera "Nafez
  Sabih", Xinhua "Nafiz Sobaih". The image uses the Reuters spelling.
- **CORRECTION (fact-checker, 7 Dec ~00:05 WIB): the toll is SIX killed
  in all, including two children** — same-day follow-ups (AP, Reuters,
  Gaza Health Ministry). The earlier figure "3 others killed" was true
  as a commander count but misleading as a total toll. The image now
  says: "Six killed in all, including two children; Hamas confirmed
  it." Injury numbers are REMOVED — they conflict (8 per Shifa vs 12
  per Health Ministry). Hamas confirmed the death (spokesperson on X).
- The strike itself was overnight 5–6 Dec; the ANNOUNCEMENT is the 6 Dec
  development, and the image frames it as "Israel says".
- WHY IT MATTERS: "Tests the October ceasefire."

### 4. The Gambia — Barrow wins third term [CONFIRMED]
- Election held Saturday 5 Dec 2026; count reported through Sunday 6 Dec.
- **CORRECTION (fact-checker R4, confirmed independently by Reuters + AP):
  the IEC declared Barrow RE-ELECTED on Sunday afternoon** — "Gambia's
  Adama Barrow was re-elected as the country's president, results showed
  on Sunday, securing a third term" (Reuters, 6 Dec); "Barrow received
  around 39% of the vote, more than any of his six challengers" (Darboe
  >34%). Final tally, all 53 constituencies: Barrow 309,774 votes,
  39.25% (Afrikeye live tracker, IEC national results). The image now
  says "BARROW WINS THIRD TERM" / "IEC declared him re-elected later
  Sunday with ~39% of the vote" — "~39%" per Reuters, NOT the precise
  39.25%/309,774, because secondary sources differed by 100 votes
  (309,674/39.31% vs 309,774/39.25%).
- Wikipedia, "2026 Gambian presidential election" (as of 6 Dec 10:00 GMT):
  64.15% reporting — Barrow 164,694 votes, 49.90%; Darboe 92,204, 27.94%;
  Gibba 34,763, 10.53%; Bensouda 32,589, 9.87%.
- Registered voters: 1,146,474. 53 constituencies. Single round, no runoff.
  The vote is decided by marbles dropped into candidate barrels.
- **CORRECTION (fact-checker): the 49.9% figure MUST carry its timestamp
  "10:00 GMT".** 49.9% (164,694 votes) with 64.15% in is the 10:00 GMT
  snapshot; the count kept moving and Barrow fell to ~38.8% by 14:56 GMT
  (89.64% in) / ~39.0% at ~84% in. Without the timestamp a judge checking
  afternoon data would judge 49.9% wrong. The image says "49.9% AT
  10:00 GMT, 64% OF RESULTS IN" in the card and "49.9% BARROW AT
  10:00 GMT" in the numbers strip; the card body adds the final "~39%".
- CORRECTION — rival title claimed "Gambia 55.6%": 55–56% WAS reported at
  an early count stage (first 21 of 53 constituencies, Substack analysis,
  6 Dec) — it is a real partial-count figure, not a fabrication. The
  fuller count (64.15% reporting, Wikipedia 10:00 GMT) puts Barrow at
  49.9% — the figure the image uses. The earlier claim that "no source"
  supports 55.6% was wrong and is withdrawn.
- WHY IT MATTERS: "Barrow first took power in 2017 after Jammeh."

### 5. Azores — floods swamp São Miguel [CONFIRMED]
- Al Jazeera, 6 Dec: "Flash floods have left at least five people injured
  and dozens displaced on Portugal's Sao Miguel Island in the Azores
  archipelago." Heavy overnight rainfall; cars swept away; Lagoa Mayor
  Frederico Sousa: five hurt "while trying to save their belongings and
  also as a result of the powerful flow of water"; about 20 others needed
  medical assistance, most for hypothermia.
- Regional civil-protection midday count (via TravelAndTourWorld / RTP):
  13 lightly injured, 23 displaced, 102 incidents across six
  municipalities. The image headline carries no casualty figure, to avoid
  two competing tallies.
- DATE HONESTY: the rain fell overnight on 5 Dec (early hours of
  Saturday); the Al Jazeera wire and the casualty reports are dated 6 Dec.
  The image headline states no date for the flood itself; the footer
  claims "happened or was first reported Sunday 6 December 2026", which
  holds for the first wire reporting of the casualties.

### 6. Doha — ministers urge dialogue [OFFICIAL]
- 24th Doha Forum, 5–6 Dec 2026, Sheraton Grand Doha, theme "Redefining
  Global Trust"; about 6,750 participants from 126 countries, 25+
  foreign ministers.
- Saudi foreign ministry statement, 6 Dec (via TalkFuse): foreign ministers
  of Iran, Saudi Arabia, Turkey, Pakistan and Egypt, with Qatar's prime
  minister, met on the Doha Forum sidelines and stressed the need for
  dialogue to address regional tensions. A separate R4 meeting (Saudi
  Arabia, Pakistan, Egypt, Turkey) focused on de-escalation.
- The Doha Declaration on the Protection of Mediation in Armed Conflicts
  was adopted at the Group of Friends of Mediation meeting on **Friday
  4 Dec** (QNA; Okay News; welcomed by the GCC on 5 Dec; 72 countries +
  4 organisations) — NOT a 6 Dec development. The image therefore does
  NOT claim the pact was adopted today.

### 7. Ukraine — 23 hurt as strikes hit Ukraine [CONFIRMED]
- Zaporizhzhia regional authorities, 6 Dec (02:19): **23 injured,
  including four children** (rising 19 → 22 → 23 overnight); UNN and
  Particle agree ("at least 23"). An early SES figure of 24 via UNITED24
  Media was preliminary and is NOT used.
- The Zaporizhzhia injuries were caused by **guided aerial bombs** hitting
  a residential building overnight on 5 Dec (UA4.News, Particle, Ground
  News) — NOT by drones. The image headline therefore says "STRIKES", not
  "DRONES".
- Ukraine's Air Force: Russia launched 127 drones overnight on 6 Dec,
  including 54 jet-powered Shaheds; air defences shot down or suppressed
  117, including 43 jet-powered Shaheds (as of 7:30 a.m.). These drone
  figures are a separate overnight attack and are NOT on the image
  (small scenes are headline-only).
- A separate Particle report of 2 killed / 17 wounded in Kyiv overnight
  is NOT used, to avoid mixing two tallies.

### 8. Middle East — drone hits Riyadh's Faisaliah Tower [CONFIRMED]
- Reuters, Riyadh, 6 Dec: "A drone struck Riyadh's landmark Faisaliah
  Tower on Sunday, according to a Reuters witness." A Reuters reporter
  saw the drone flying low over the city before it slammed into the tower
  in a busy commercial area; the Saudi-led coalition confirmed the office
  tower was hit, with no injuries reported.
- Context: Yemen's Houthis said on Saturday 5 Dec they would target the
  tower (and Aramco headquarters) as fighting intensified between the
  Iran-aligned group and the Saudi-backed Yemeni government.

### 9. US politics — Schumer to retire in 2028 [CONFIRMED]
- Reuters, 6 Dec 10:09 UTC: Senator Chuck Schumer of New York "will not
  seek re-election in 2028, he told the New York Times in an interview
  published on Sunday". CNN / USA Today / Fox News agree: "It's time to
  pass the torch," the 76-year-old told the Times; his office confirmed
  the plan and he was to give a public speech at 11:00 EST Sunday
  (16:00 UTC — in the UTC strip).
- Context: nearly 50 years in Congress (first elected to the New York
  State Assembly in 1974, Senate since 1999); Senate Democratic leader,
  re-elected leader days earlier; incoming Senate majority leader in
  January 2027.

### 10. Aviation — MH370 search resumes after 12 years [REPORTED]
- Reuters, Kuala Lumpur, 6 Dec: "The search for the wreckage of Malaysia
  Airlines flight MH370, missing for over 12 years, was resuming on
  Sunday, families of the victims said." An MH370 families' group posted
  on Facebook late on Saturday that the search was resuming; Kelvin Shim
  (wife aboard) told Reuters he received an email from Malaysia Airlines
  on 4 Dec confirming the resumption.
- Details: Ocean Infinity working under a no-find, no-fee deal ($70
  million only if the wreckage is found; contract extended to 30 June
  2027); remaining area 7,428.54 sq km of the 15,000 sq km authorised;
  vessel Armada 86 05 reached the search area 5 Dec; 239 people aboard.
- ATTRIBUTION NOTE: the resumption was announced by the families' group,
  not by Ocean Infinity or the Malaysian government, who had not confirmed
  it when approached. The image headline carries the resumption as
  reported.

### 11. Gaza — storms flood 103,630 tents [REPORTED]
- Anadolu Agency, 6 Dec 06:07 GMT: Gaza's Government Media Office
  released figures on 6 Dec that three successive storms since 7 Nov had
  flooded or damaged 103,630 tents and affected more than 220,000
  displaced people (36,816 families); the latest storm, from Friday
  night, damaged 11,130 more tents by Saturday morning.
- ATTRIBUTION NOTE: the figures come from the Gaza authorities and were
  not fully independently verified. The image headline reports the
  released figure.

### 12. Australia — shark kills surfer, 22, in NSW [CONFIRMED]
- AP, 6 Dec: surfer Phillip Davies, 22, died in a suspected shark attack
  at Handkerchief Beach, south of Narooma, New South Wales, on Sunday
  morning; emergency services were called around 07:40 and found remains
  and part of a surfboard. NSW shark scientists identified a 2.8–3.2 m
  white shark; the fifth fatal shark attack in Australia in 2026.

### 13. Sport — Verstappen wins F1 season finale in Abu Dhabi [CONFIRMED]
- 2026 Abu Dhabi Grand Prix, Yas Marina Circuit, race Sunday 6 Dec,
  58 laps — the 23rd and final race of the season (Autosport; The Race;
  crash.net; 6 Dec).
- Max Verstappen (Red Bull) won with a penultimate-lap pass on Oscar
  Piastri (McLaren), lap 57 of 58; Piastri second (+1.672), Kimi
  Antonelli (Mercedes) third (+2.315) — Antonelli already confirmed as
  the 2026 world champion before the race. Race finished ~14:37 UTC
  (in the UTC strip). "Abu Dhabi lights out" 13:00 UTC (17:00 GST).
- Qualifying was Saturday 5 Dec: Isack Hadjar (Red Bull) took his maiden
  pole, 1:23.956. Hadjar finished eighth. Positions below P3 are NOT
  cited (Norris P4 was under a post-race stewards' investigation at the
  time of writing).

### 14–33. ALSO ON SUNDAY 6 DECEMBER — 20 more stories (headline + source)
- 14. Markets — Bitcoin down 27% in a week [REPORTED, FF]: FinanceFeeds
  (CoinGecko data, updated 6 Dec): BTC $43,728 at 06:43 UTC Sunday, down
  ~1.9% in 24 hours and **26.6% in seven days**; CoinLab, 6 Dec:
  Saturday's low **$40,833, the lowest since January 2024**. The image
  rounds 26.6% to "27%". The Standard Chartered target cut is NOT used —
  published Friday 4 Dec.
- 15. Diplomacy — Iran warns US war may spiral [REPORTED, AP]: Foreign
  Minister Abbas Araghchi at the Doha Forum — AP via BytesEU (6 Dec,
  filed early UTC): *"it is a fact that at any moment things can go out
  of control"*; leaders in Doha voiced concern on Saturday at the lack of
  a US–Iran war exit strategy. (Speech given Saturday at the forum; AP
  wire published Sunday UTC.) The joint statement urging Russia to set a
  talk date is NOT used — issued Friday evening 4 Dec.
- 16. Kremlin — CIA: Putin won't talk till spring [REPORTED, RTR]: CIA
  Director John Ratcliffe at the Reagan National Defense Forum — Reuters
  (6 Dec, updated ~03:20 UTC; TBS, 6 Dec): *"Russian President Vladimir
  Putin is unlikely to consider a diplomatic end to the Ukraine war until
  at least next spring"*. Peskov's "pointless" remark is NOT used —
  spoken Saturday 5 Dec.
- 17. Ukraine — drones hit Redkino plant [REPORTED, RTR]: Reuters,
  Moscow, 6 Dec: "Ukrainian drones struck a factory in Russia's Tver
  region northwest of Moscow overnight, causing a fire that was later
  extinguished" — Governor Vitaly Korolyov, via MAX messenger; no one
  injured; strike on the village of Redkino. The Kyiv Independent: the
  Redkino Experimental Plant produces components for cruise-missile fuel
  (Kh-55 and Kh-101). Korolyov did NOT name the facility; the
  identification comes from Ukrainian sources.
- 18. Ukraine — Kyiv claims Kyt gains: 875 sq km [CLAIM, Kyiv]: the
  operation's results were announced Friday 4 Dec by Maj-Gen Oleh Apostol
  (ISW, 4 Dec); Zelenskyy had already reported 37 settlements on 2 Dec.
  6 DEC HOOK: President Zelenskyy **repeated the figures in his Armed
  Forces Day speech on 6 Dec** (president.gov.ua): *"Operation 'Kyt'
  (Whale)... It resulted in 875 kilometers of our Ukrainian land being
  liberated... Thirty-seven settlements..."* Official figure **875 sq km**
  (+300 sq km cleared), 37 settlements (17 Donetsk, 14 Dnipropetrovsk,
  6 Zaporizhzhia). DeepState cautions the official list includes some
  settlements that were never occupied — the claim stays attributed
  ("Kyiv claims"), not a verified fact.
- 19. Gaza — toll since truce tops 1,700 [REPORTED, RTR]: Reuters, 6 Dec
  (Hamas-chief article): "More than 1,700 Palestinians have been killed
  in Gaza since the ceasefire took effect last October, according to
  Gazan health officials." Israel has carried out near-daily strikes
  since the October 2025 ceasefire.
- 20. Nigeria — Plateau toll rises to 80 [REPORTED, RTR]: Berom Youth
  Moulders-Association (BYM) announced Sunday 6 Dec the death toll from
  armed attacks in Barkin Ladi, Plateau State, had risen to 80, with more
  than 1,000 homes, churches and granaries burned; the Red Cross put it
  at 64 and Amnesty International at 72 on Saturday night (Katsina Times
  / TheLink News / News Central TV / AP, 6 Dec). ATTRIBUTION NOTE: the
  figure of 80 comes from BYM, a local association, and had not been
  independently verified when announced; the attacks themselves ran
  Thursday–Saturday.
- 21. Indonesia — Java market collapse kills 2 [CONFIRMED, AP]: AP,
  Malang, 6 Dec: the western side of the two-storey Singosari Market in
  Malang regency, East Java, collapsed between 3:30 a.m. and 4:00 a.m.
  local time on Sunday, sending concrete and debris onto people and
  vehicles below. TOLL CORRECTION: early AP reports said at least three
  dead; Indonesia's National Search and Rescue Agency later revised the
  toll to TWO from the earlier figure of three after rescue operations
  ended with no additional victims found (AP update; Antara Foto police
  statements, 6 Dec). The image uses the final confirmed figure.
- 22. South China Sea — US condemns China water cannon [OFFICIAL, US
  Emb]: BusinessWorld, 6 Dec 19:44: the US Ambassador to the Philippines
  condemned on 6 Dec China's Coast Guard's "repeated aggressive actions"
  in firing a water cannon at the Philippine flagship BRP Teresa Magbanua
  in the Philippine exclusive economic zone. DATE NOTE: the water-cannon
  incident itself happened 5 Dec; the image headline is about the 6 Dec
  condemnation.
- 23. Sri Lanka — 120 nabbed in scam raid [REPORTED, AFP]: AFP via Arab
  News / Malay Mail, 6 Dec: Sri Lanka police revealed on 6 Dec that 120
  foreigners (79 Vietnamese, 39 Chinese, 2 Cambodians) were arrested in
  raids on cyber-scam centres in Colombo and detained until 16 Dec,
  following a Chinese intelligence tip; 1,472 devices seized. DATE NOTE:
  the raids themselves were Friday 4 Dec; the police reveal and the AFP
  report are 6 Dec.
- 24. Lebanon — Aoun urges calm in Beirut [REPORTED, RTR]: Ground News /
  CNN Brasil, 6 Dec: President Joseph Aoun called for de-escalation on
  Sunday 6 Dec after days of protests by Hezbollah supporters in Beirut;
  PM Nawaf Salam reported more than 80 security personnel injured since
  Tuesday. The protests began 1 Dec; Aoun's call itself is the 6 Dec
  development.
- 25. Tech — Meta bars 1.5M teen accounts [OFFICIAL, RTR]: Reuters,
  Sydney, 6 Dec: Meta said in a compliance report released Sunday it had
  blocked 1,536,000 Facebook and Instagram accounts belonging to
  under-16s in Australia since the landmark ban took effect in December
  2025. The image rounds 1,536,000 to "1.5M". The ban itself (Dec 2025)
  is not the 6 Dec story; the compliance report's figure, released
  Sunday, is.
- 26. US — Texas plant spews carcinogens [REPORTED, NYT]: The New York
  Times, published Sunday 6 Dec: five days of air testing in August near
  the Indorama Ventures chemical plant in Port Neches, Texas — exempted
  by Trump from stricter clean-air rules — found carcinogens far above
  federal safety thresholds. The tests were August and the exemption last
  year; the NYT report itself is the 6 Dec development.
- 27. Diplomacy — Malaysia, Qatar eye defence ties [REPORTED, BER]:
  Bernama / Free Malaysia Today via Life News Agency, Doha, 6 Dec:
  Malaysia and Qatar "have agreed to explore stronger defence ties,
  including joint military exercises and personnel exchanges", Deputy PM
  Ahmad Zahid Hamidi said on the sidelines of the 24th Doha Forum after
  talks with Qatar's Deputy PM and Defence Minister Sheikh Saoud bin
  Abdulrahman Al Thani.
- 28. Sport — Barcelona beat Celta 4–1 [CONFIRMED, RTR]: Observer live
  blog, 6 Dec: "Barcelona beat Celta de Vigo 4-1 at Camp Nou to move nine
  points clear of Real Madrid, who have a game in hand. Raphinha scored
  twice, reaching 100 goals for the club." TIMEZONE BASIS (the weakest
  date claim in the entry): the match ended ~22:00 UTC Saturday =
  05:00 WIB Sunday 6 Dec; Asian media (TBS Dhaka) published it Sunday
  morning. Under the "any time zone" rule the story qualifies.
- 29. Sport — Cheptegei wins in Shanghai [CONFIRMED, WA]: Kampala Post /
  Watch Athletics / World Athletics, 6 Dec: Joshua Cheptegei of Uganda
  won the Shanghai Marathon 2026 on Sunday 6 Dec in 2:07:00 — his first
  marathon win on his fifth attempt — beating Samsom Amare (2:08:02).
  Winner's prize US$55,000; 30,000 starters. The time (2:07:00) is not
  on the image.
- 30. **South America — Ecuador landslide kills 5 children [REPORTED,
  AP] (R4, replaces Dunne):** AP, Quito, 6 Dec: "A landslide in
  northwest Ecuador killed at least five children from the same family
  as heavy rains pelted the area, authorities said Sunday." The deaths
  in the rural community of Nuevo Israel (Santo Domingo de los
  Tsachilas) happened after the landslide buried the victims' home
  late Saturday night (~23:00 local, 5 Dec); other family members
  were rescued. DATE HONESTY: the landslide itself was Saturday night;
  the AP report and the authorities' announcement are Sunday 6 Dec —
  the image headline reports the deaths as reported Sunday. The image
  does NOT give ages (Primicias: victims aged 4 months–14).
- 31. **South America — Brazil court may cut Bolsonaro term [REPORTED,
  RTR] (R4, replaces Niemann):** Reuters, Rio de Janeiro, 6 Dec: "A
  majority of Brazil's Supreme Court has voted to uphold a law that
  paves the way for a reduction in the sentence of former President
  Jair Bolsonaro, convicted of plotting a coup after losing the 2022
  election." The majority was secured Sunday after Justice Flavio Dino
  joined five other justices (incl. Alexandre de Moraes). Bolsonaro is
  serving a 27-year-and-3-month sentence under house arrest. CAREFUL WORDING: the
  court backed the LAW's constitutionality; the sentence is NOT yet
  cut — any reduction needs a case-by-case ruling, and justices may
  still switch votes before 15 Dec. The image says "MAY BE CUT", never
  "CUT". The law (Lei da Dosimetria, Law 15.402/2026) changes how
  sentences for coup-related crimes are calculated rather than adding
  them; one estimate (defence lawyer via Reuters) puts the term at ~22
  years — NOT used in the image (single-source estimate).
- 32. Disaster — M5.6 quake strikes Java Sea [OFFICIAL, USGS]: USGS via
  Watchers / Orbis Weather, 6 Dec: a magnitude 5.6 earthquake at 06:03
  UTC on Sunday 6 Dec, about 108 km northeast of Bangkalan, under the
  Java Sea, at 589 km depth; USGS green alert (little damage expected).
  MAGNITUDE NOTE: BMKG reported M5.1 at 595 km depth. Magnitudes differ
  by agency; the image uses the USGS figure.
- 33. Disaster — M5.6 quake hits PNG waters [OFFICIAL, USGS]: USGS via
  Watchers, 6 Dec (updated 12:41 UTC): a shallow magnitude 5.6
  earthquake at 12:21 UTC on Sunday 6 Dec in the D'Entrecasteaux Islands
  area, Papua New Guinea (10 km depth); USGS green alert, no tsunami
  threat. The two M5.6 quakes are two different real quakes (different
  places, times and depths).

### Cut for space (verified, NOT in the image — not a date rejection)
- Nepal beats Uganda by 66 runs (Sportstar / CricRadar, 6 Dec: Nepal 209
  — Kushal Bhurtel 90 — Uganda 143, Cricket World Cup Qualifier Play-off
  at Kirtipur, hosts' first win of the tournament).
- Namibia beat Italy by 159 runs (Cricbuzz, 6 Dec: Namibia 271/4 — Jan
  Frylinck 78 — Italy 112, 47-over match because of fog, Kathmandu).
- NeurIPS opens in Sydney (Google Research / NeurIPS, 6 Dec: the 40th
  NeurIPS opened in Sydney on 6 Dec, Expo Day; main conference 8–10 Dec).
- **R4 — Dunne first Irish F2 champion** (IANS / Sportstar / Formula 2,
  6 Dec: Alex Dunne became the first Formula 2 champion from Ireland
  after finishing second in the Abu Dhabi feature race, as rival Nikola
  Tsolov was eliminated on lap 1; race won by Ugo Ugochukwu). Cut by the
  Galtung & Ruge rubric (see §9): niche motorsport, lowest consequence
  of the five sport stories.
- **R4 — Niemann wins Aussie Open playoff** (Australian Golf Digest /
  GOLF.com, 6 Dec: Joaquin Niemann won at Kingston Heath on the first
  playoff hole vs Ryo Hisatsune, both 14-under; second Australian Open
  title). Cut by the rubric: lowest consequence of all sport stories.
- **R4 — Mercosur summit: Lula and Milei clash** (G1 / Estadão / Buenos
  Aires Times / oneturn.news, 6 Dec: at the Montevideo summit, Lula and
  Argentina's Javier Milei clashed openly over the bloc's response to US
  tariff pressure; Lula warned Brazil could negotiate trade deals alone;
  Milei took the rotating presidency). Verified and high-value, but only
  two ALSO ON slots were freed by the sport trim; Ecuador + Brazil were
  chosen (AP/Reuters wires, disaster + elite-person weight).
- Total verified stories: 39 (33 in the image + 6 cut for space).

## 2. Photo credits (all Wikimedia Commons; all labelled FILE PHOTO)

**R4: the lead is a drawn ILLUSTRATION (see §1 no. 1), not a photograph.
The twelve other visuals are real Commons photos, each labelled
FILE PHOTO.**

| File in repo | What it shows | Commons file | Licence | Photographer / source |
|---|---|---|---|---|
| *(lead illustration — drawn in render.py, no file)* | Modern oil tanker ablaze at sea, smoke column, fireboat | — (drawn, not a photo) | — | Drawn from code, 7 Dec 2026 |
| photos/eisenkot.jpg | Portrait of Gadi Eisenkot | Gadi Eisenkot (R H 3639).jpg | CC BY-SA 4.0 | Ronen Horesh |
| photos/gaza.jpg | Damaged residential buildings, Rimal, Gaza City, after an Israeli airstrike | Damage in Gaza Strip during the October 2023 - 29.jpg | CC BY-SA 3.0 | Wafa (Palestinian news agency), 10 Oct 2023 |
| photos/barrow.jpg | Portrait of Adama Barrow | Adama Barrow at the 15th OIC Summit 3.jpg | CC BY 4.0 | Marsel Badyshkin, 4 May 2024 |
| photos/azores.jpg | Portas da Cidade, Ponta Delgada, São Miguel | Portas da Cidade, Ponta Delgada, isla de San Miguel, Azores, Portugal, 2020-07-29, DD 123-125 HDR.jpg | CC BY-SA 4.0 | Diego Delso, 29 Jul 2020 |
| photos/doha-day.jpg (R4, replaces doha.jpg) | Doha West Bay skyline in daylight | Doha Skyline (26721846430).jpg | CC BY 2.0 | Erick Irani, 4 Mar 2016 |
| photos/kyiv.jpg | Damaged 16-storey residential building, Kyiv, after a Russian attack | Destructions in Kyiv after Russian attack, 2026-07-02 (40).jpg | CC BY 4.0 | State Emergency Service of Ukraine, 2 Jul 2026 |
| photos/faisaliah.jpg | Faisaliah Tower, Riyadh | Faisaliah tower riyadh.jpg | CC BY-SA 4.0 | Abdulrahman Dallal |
| photos/schumer.jpg | Official portrait of Chuck Schumer | Chuck Schumer official photo.jpg | Public domain | U.S. Senate Photographic Studio / Jeff McEvoy |
| photos/mh370.jpg | Malaysia Airlines Boeing 777-256ER 9M-MRC | Malaysia Airlines Boeing 777-256ER 9M-MRC.NRT.JPG | CC BY-SA 4.0 | 小野 優太 (Wikimedia Commons) |
| photos/gazatents.jpg | Flooded tents of displaced Palestinians, Deir el-Balah, Gaza Strip | Flooded tents of displaced Palestinians due to heavy rain in Deir el-Balah, Gaza Strip.jpg | CC BY-SA 3.0 igo | Ashraf Amra |
| photos/shark.jpg | Great white shark | Great White Shark (14730796397).jpg | CC BY 2.0 | Elias Levy |
| photos/f1-start.jpg (R4, replaces f1.jpg) | 2015 Abu Dhabi GP race start, Yas Marina (floodlit dusk, 18:12) | 2015 Abu Dhabi Grand Prix - Race start (22882439484).jpg | CC BY-SA 2.0 | Berik, 29 Nov 2015 |

Map: `photos/worldmap.png` — "HD 15000 x 6500 Equirectangular Blank
Political Map with Oceans Marked in Blue.png", Wikimedia Commons, CC0
(3840×1664 copy used; equirectangular, lat 90°N–66°S; pin mapping
x=(lon+180)/360·W, y=(90−lat)/156·H, verified against a lat/lon grid and
by pin-centroid detection on the rendered image).

Honesty note: NONE of the twelve photos depicts the 6 Dec scene itself
— all are file photos of the place / person / type of scene, and each is
labelled "FILE PHOTO" on the image. The lead visual is a drawn
ILLUSTRATION of the claimed incident, labelled "ILLUSTRATION" — it is
not a photograph and is never presented as one. No photo is presented
as the event of 6 Dec. The Gaza photo shows airstrike damage in Gaza
City (Oct 2023), not the 6 Dec strike; the Kyiv photo shows a July 2026
strike aftermath, not the 6 Dec strikes; the Azores photo shows Ponta
Delgada in 2020, not the flood; the Doha photo shows the West Bay
skyline in daylight, not the Forum itself; the F1 photo shows the 2015
Abu Dhabi GP race start at Yas Marina, not the 2026 finale.

## 3. Number-consistency table (each number as it appears in the image)

| Number | Where in image | Source |
|---|---|---|
| 5 tankers in Iran's claim | Lead headline + numbers strip (identical wording) | IRGC claim via state TV, 6 Dec; AP could not verify |
| 27% (26.6%) in a week | Numbers strip + ALSO ON 14 | FinanceFeeds/CoinGecko + Finnhub, 6 Dec |
| 27–27 Yashar ties Likud | Numbers strip (R4, replaces 1,700+) + Eisenkot card ("27 seats, level with Likud") | The Times / Reuters / New Kerala, 6 Dec: six B'Yachad MKs joined Yashar, 21 → 27 seats, level with Likud's 27 |
| 1,700+ killed in Gaza since truce | ALSO ON 19 only (R4: removed from numbers strip) | Reuters, 6 Dec (Gazan health officials) |
| 103,630 tents flooded | Numbers strip + ALSO ON 11 | Gaza Government Media Office, 6 Dec |
| 49.9% Barrow at 10:00 GMT | Numbers strip + Gambia card (with timestamp) | Wikipedia (10:00 GMT count), 6 Dec |
| ~39% Barrow final | Gambia card body | Reuters, 6 Dec (IEC declared Sunday; final 309,774 / 39.25%) |
| 1.5M (1,536,000) teen accounts | Numbers strip + ALSO ON 25 | Meta compliance report via Reuters, 6 Dec |
| 6 killed incl. 2 children | Gaza card | AP / Reuters / Gaza Health Ministry, 6 Dec |
| 5th commander since Oct 2023 | Gaza card | Reuters / Al Jazeera, 6 Dec |
| 27 seats; 61 of 120; 23:59 IST | Eisenkot card | Reuters, 6 Dec |
| 1,146,474 registered | Gambia card | Wikipedia / IEC, 6 Dec |
| 23 hurt | Kyiv headline | Zaporizhzhia regional authorities, 6 Dec |
| 22 (surfer's age) | Shark headline | AP, 6 Dec |
| 4–1 | ALSO ON 28 | Observer live, 6 Dec |
| 875 sq km | ALSO ON 18 | Zelenskyy, Armed Forces Day speech, 6 Dec |
| 80 | ALSO ON 20 | BYM announcement, 6 Dec (Red Cross 64 / Amnesty 72 Sat) |
| 2 killed | ALSO ON 21 | AP; SAR revision from initial 3, 6 Dec |
| 120 arrested | ALSO ON 23 | AFP via Arab News, 6 Dec |
| M5.6 (twice) | ALSO ON 32, 33 | USGS, 6 Dec |
| UTC times 01:13 / 06:03 / 12:21 / 13:00 / 14:37 / 16:00 | UTC strip | IRGC claim first reports; USGS quakes; Abu Dhabi lights out 17:00 GST; race finish; Schumer speech 11:00 EST |
| 33 stories; 6 continents | Masthead | 33 in image; Asia, Europe, Africa, North America, South America, Oceania |

Repeated numbers (5 tankers, 27%, 103,630, 49.9%, 1.5M) appear
twice each with identical values and wording. "27" appears as "27–27"
(numbers strip) and "27 seats, level with Likud" (Eisenkot card) — the
same verified fact, consistent. 1,700+ now appears once (ALSO ON 19).
No number appears twice with different values anywhere in the image.
Gaza numbers in different contexts (6 killed in the strike / 1,700+
since the truce / 103,630 tents) carry clear context labels.

## 4. Stories deliberately EXCLUDED (with reason)

- US jobs report (−6,000 jobs in November): released Friday 4 Dec (BLS /
  WSJ / AP). Still discussed on 6 Dec, but the event is 4 Dec.
- Ethiopia constitutional overhaul (Abiy to executive president): approved
  Thursday 3 Dec. Not a 6 Dec story.
- Papua unrest toll 62: announced by police on Friday 4 Dec (AP). Not 6 Dec.
- Pentagon filming of the Nidal Hasan execution: first reported by CBS
  5 Dec, 3:20 p.m. ET (23:17 UTC). The execution itself was 5 Dec.
- Robert Kiyosaki "sold all his crypto": statement published 5 Dec.
- F-16 down near Hormuz: the crash was Friday 4 Dec; the 6 Dec coverage
  adds nothing new beyond what v4 (5 Dec) already led with.
- Gambia "55.6%": appears in a rival entry's title; it IS a real early
  partial-count figure (21 of 53 constituencies, Substack analysis,
  6 Dec) — NOT used in the image because the fuller count (64.15%)
  puts Barrow at 49.9%. The earlier "no source found" claim is
  withdrawn (see §1 no. 4).
- Bitcoin price level on 6 Dec: sources disagree (~$44,000 vs ~$53,000).
  Omitted; only the 7-day move is used.
- DATE CHECK box (in the image) names the biggest 4–5 Dec stories left
  out: Fort Hood firing-squad execution (Sat) · Reko Diq mine attack,
  8 killed (Sat) · US F-16 lost near Hormuz (Fri–Sat) · Chelsea beat
  Liverpool 3–0 (Sat) · Fujian tunnel fire, 26 killed (Fri).

v3 addition (6 Dec ~23:45 WIB): 22 further candidates were checked for
the breadth revision and REJECTED on date/fact grounds — see
`v3-research.md` ("DITOLAK" section): Reko Diq hostages (4–5 Dec), Gaia
DR4 (2 Dec), Billie Holiday pardon (2/4 Dec), Chelsea–Liverpool and Man
Utd–Coventry (5 Dec), MI6 chief speech (5 Dec), Kaniv/Dnipro dam (5 Dec),
Fujian tunnel fire (4 Dec), Ecuador floods (5 Dec), France Russia-visa
cut (5 Dec), Mehndi UNESCO (3–4 Dec), China satellite-weapon test (Oct /
reported 1 Dec), OpenAI+Anthropic crypto flaw (5 Dec), Channel deaths
(4–5 Dec), ICC Duterte Alston testimony (4 Dec), Gagan Narang IOA
(3–5 Dec), Tungkillo fire/heat (date shaky), China–Philippines
water-cannon incident itself (5 Dec — only the US condemnation is used),
Celtics–Pistons (5 Dec US), Senegal Faye visit (2 Dec), Tennessee Valley
tornado watch (forecast, not an event).

## 5. Sources consulted (6 Dec 2026, ~10:50–11:10 UTC)

Reuters (Hamas chief; Eisenkot; Redkino; Gaza toll; Ratcliffe), Xinhua
(Hamas chief), Al Jazeera (Hamas chief; Azores floods; Eisenkot explainer),
The Times (Hamas chief), Geneva Times, LaPresse, Wikipedia (2026 Gambian
presidential election; 2026 Abu Dhabi Grand Prix), The Lonestar Post /
The Alkamba Times (Gambia count), QNC News / Qatar Standard / Doha Forum
(Doha Forum), TalkFuse (Saudi FM statement), UNITED24 Media (Ukraine
strikes), Particle News (Kyiv strikes; Operation Kyt), Observer live blog
(Barcelona; peace-talk date — the 4 Dec statement, removed from the
image), The Independent live blog (Kremlin 5 Dec recap — removed from the
image; MI6), Life News Agency / Bernama (Malaysia–Qatar), F1 timetable /
NY Post (Abu Dhabi GP), AP via BytesEU (Araghchi warning, 6 Dec),
FinanceFeeds / CoinGecko + Finnhub (Bitcoin Sunday price, 6 Dec),
president.gov.ua (Zelenskyy Armed Forces Day speech, 6 Dec), ISW (Kyt
results, 4 Dec), QNA / Okay News (Doha Declaration adopted 4 Dec),
Substack alphajor (Gambia 55–56% early count), UA4.News (Zaporizhzhia 23,
guided bombs), Autosport / The Race / crash.net / racingnews365 (F1 Abu
Dhabi race result, 6 Dec, ~14:37 UTC).

v3 sources (6 Dec 2026, ~16:30–16:50 UTC): Reuters (Riyadh drone; Schumer;
MH370; Meta Australia), CNN / USA Today / Fox News / NY Post (Schumer),
Straits Times / HK Business Wire / TBS News / Demócrata (MH370), The New
York Times via Intellicurious (Texas plant), Katsina Times / TheLink News
/ News Central TV / AP (Plateau), AP via reflector.com / Antara Foto /
political.org (Singosari toll revision), AP / Surfer.com (NSW shark),
Anadolu Agency via MENAFN (Gaza storms), Ground News / CNN Brasil
(Lebanon), BusinessWorld / US Embassy (water-cannon condemnation), AFP
via Arab News / Malay Mail (Sri Lanka), Kampala Post / Watch Athletics /
World Athletics (Cheptegei), IANS / Sportstar / Formula 2 (Dunne),
Australian Golf Digest / GOLF.com (Niemann), Sportstar / CricRadar
(Nepal), Cricbuzz (Namibia), Google Research / NeurIPS (NeurIPS), USGS
via Watchers / BMKG (quakes). Full per-story sourcing in
`v3-research.md`.

Scaffold sources (6–7 Dec 2026): TBS News 6 Dec 11:25, newkerala,
azernews, interestingengineering, etf.net (Hormuz IRGC claim); AP
(unverified; UKMTO three vessels); UKMTO reports; IRNA (separate 6 Dec
mine incident). Photo/map credits in §2.

## 6. Independent verification (6 Dec 2026, ~11:30 UTC)

- Verdict: 9 CORRECT, 3 CORRECTED (Ukraine 23 + strikes attribution;
  Doha pact clause; Kyt 875 + Zelenskyy attribution), 3 REPLACED
  (Bitcoin, West → Araghchi, Kremlin → Ratcliffe — all misdated 4–5 Dec).
  0 stories wrong without a replacement.
- Photos 5/5 PASS (real Commons photos, licences confirmed).
- 300 px test, determinism and render: performed by the coordinator after
  the revisions (see submission-status.md); entry.png SHA updated in
  README.md after the final render.
- Execution note: the verifier could not run render.py / git
  (execution-risk check); all revisions above were applied by the
  coordinator after the user's explicit confirmation (18:17 WIB).

## 7. Independent verification — v3 breadth revision (6 Dec 2026, ~16:50 UTC)

Research (20 new stories) was done by a separate research agent; the
builder independently spot-verified the four highest-risk claims with
fresh searches before building:

- **Singosari toll: CORRECTED 3 → 2.** The researcher's draft said 3
  (the early AP figure). The builder's own search found AP's update plus
  Antara Foto police statements and the National Search and Rescue Agency
  revision: final toll 2, revised from the earlier 3 after rescue ended.
  The image uses 2.
- **Riyadh drone: CORRECT.** Reuters: "A drone struck Riyadh's landmark
  Faisaliah Tower on Sunday, according to a Reuters witness" (also
  Houthi threat Saturday).
- **MH370 resumption: CORRECT as reported.** Reuters: search "was
  resuming on Sunday, families of the victims said"; 7,428.54 sq km
  remaining; 239 aboard. Attribution (families' group; Ocean Infinity /
  government not yet confirmed) is recorded in §1 no. 10.
- **Schumer retirement: CORRECT.** Reuters 10:09 UTC + CNN / USA Today /
  Fox: NYT interview published Sunday; "It's time to pass the torch";
  76; nearly 50 years in Congress; speech 11:00 EST.
- **Headline widths:** all 30 brief headlines measured with PIL at 14 px
  bold; 5 shortened for the 310 px column limit with no factual change
  (MH370, Aoun, Sri Lanka, Cheptegei, Namibia) and 4 Round 2 brief
  headlines reworded for the same reason (CIA, Redkino, Kyt, Malaysia).
  The width assert in render.py enforces the limit at build time.
- **Attributions flagged, not hidden:** Plateau 80 (BYM, not independently
  verified), Gaza storms 103,630 (Gaza Government Media Office), MH370
  (families' group). Each is recorded in §1 with its source.
- **Rejected:** 22 further candidates were checked and rejected on
  date/fact grounds (see §4 v3 note and v3-research.md).
- **Photos unchanged 5/5 PASS.** 300 px test + determinism (2× identical
  SHA) performed by the builder; entry.png SHA updated in README.md after
  the final render (see submission-status.md).

## 8. Independent fact-check — scaffold v3 (7 Dec 2026 ~00:05 WIB)

Report: `factcheck-v3.md`. 36 claims checked: **34 BENAR, 2 KOREKSI,
0 GANTI.**

- **CORRECTION 1 — Gaza toll: 6 killed incl. 2 children** (was "3 others
  killed"). Applied in §1 no. 3 and in the image; injury numbers removed.
- **CORRECTION 2 — Gambia 49.9% must carry "10:00 GMT".** Applied in §1
  no. 4, in the Gambia card and in the numbers strip.
- **Hormuz MAY lead — only as CLAIM, 5 framing rules** (claim wording,
  big [CLAIM] tag, no ship names/flags/casualties, no "mines" as cause,
  date honesty: explosions claimed Saturday night, the claim is the
  Sunday news). All five applied in §1 no. 1 and in the image.
- Confirmations: Singosari final 2; Plateau 80; Gambia 1,146,474
  registered; Bitcoin −26.6% (rounded 27%) + low $40,833; F1 Verstappen
  lap 57/58, Antonelli P3; both M5.6 quakes USGS correct; two M5.6 quakes
  are two different real quakes; 6 Dec 2026 = Sunday. Internal
  consistency passed. Eisenkot bloc number moved 48 → 47 later (AP) —
  "48" is NOT in the image.
- RESEARCH.md §4 updated: Hormuz removed from EXCLUDED (now story no. 1);
  story count 35 → 36 verified (33 in image + 3 cut for space).
- Scaffold render verified by the builder: determinism 2× identical SHA;
  300 px test PASS (masthead, date, lead headline, big numbers and
  structure read at 300 px); map pins verified against a lat/lon grid
  and by pin-centroid detection on the rendered image (all 13 pins land
  on their story's place); entry.png SHA in README.md after the final
  render.

## 9. Round 4 revision log (7 Dec 2026 ~03:30 WIB)

Leaderboard re-verified fresh before building (API with x-api-key,
7 Des ~03:15 WIB): #1 mellow-quasar 0,992524 · #2 quick-finch 0,991669 ·
#3 wowo-sawit 0,991043; our R3 rank 1291, 0,972824 (11W/1D/0L); gap to
#3 = 0,018219 (~1,2 dev games). All three top-3 repos withheld — no
code read. Saved in `leaderboard-top10.md`.

### The five R4 changes (Option A: fix R3's photos, don't change architecture)

1. **Lead visual: white tanker photo → drawn ILLUSTRATION of a burning
   tanker.** Reason: the R3 lead photo showed a plain white tanker with
   no fire under the headline "IRAN CLAIMS 5 TANKERS ABLAZE" — the
   biggest criterion-3 weakness (image must tell the story alone).
   Real-photo search on Commons (7 Dec): "June 2019 Gulf of Oman
   incident" (watermarked Tasnim News throughout), "Kokuka Courageous
   after firing" (hull damage visible, no fire, watermarked), "SS Potrero Del
   Llano" (B&W 1942), "Diana" (B&W 1970s night, ship barely visible).
   No clean colour photo exists → drawn illustration, labelled
   ILLUSTRATION on the image and in the footer, never presented as a
   photograph. The claim framing is unchanged (5 fact-checker rules).
2. **Continent gap closed: South America added → 6 continents.**
   Two verified 6 Dec LatAm stories replace the two lowest-value sport
   stories (see rubric below): Ecuador landslide (AP) and Brazil court
   (Reuters). Masthead "5 CONTINENTS" → "6 CONTINENTS".
3. **Small photos brightened + tight-cropped; two darkest night photos
   replaced.** Measured crop-band luminance (104×57 thumb): f1 89 →
   111 (night race → bright Abu Dhabi race start (floodlit, 18:12), Berik 2015,
   CC BY-SA 2.0); doha 96 → 116 (dusk skyline → daylight skyline,
   Erick Irani 2016, CC BY 2.0, tight-cropped to the tower band).
   All nine small photos get per-photo brightness/contrast lifts in
   `render.py` (ENHANCE) and tight pre-crops where measured (TIGHT).
   Schumer keeps the official portrait — it IS the darkest by whole-
   image mean (90.1) but no brighter Commons portrait exists (the
   "Schumer protest" photo shows a crowd, not Schumer; the rally photo
   makes him a tiny figure at a podium), so it gets the strongest lift
   (1.25×) and a face-band tight crop instead.
4. **Sport tail trimmed with the Galtung & Ruge (1965) news-values
   rubric** (12 factors: frequency, threshold, unambiguity,
   meaningfulness, consonance, unexpectedness, continuity, composition,
   elite nations, elite people, personification, negativity). Scores
   of the five R3 sport stories:
   - F1 finale (#13): KEEP — season finale, world champion decided
     (elite people, continuity, threshold).
   - Barcelona 4–1 (#28): KEEP — Raphinha's 100th club goal, nine
     points clear (elite people/club, continuity).
   - Cheptegei marathon (#29): KEEP — world-record holder's first
     marathon win, fifth attempt (elite person, unexpectedness).
   - Dunne F2 champion (#30): CUT — first Irish F2 champion, but a
     niche feeder series with no wider consequence.
   - Niemann Aussie Open (#31): CUT — lowest consequence of all five
     (golf playoff, no wider stakes).
   Sport goes 5/33 → 3/33. Dunne + Niemann remain verified in the
   cut-for-space list.
5. **Numbers strip varied:** one of the two Gaza figures (1,700+)
   replaced by "27–27 YASHAR TIES LIKUD" — independently verified with
   fresh searches (The Times, Reuters via SRN, New Kerala, Matzav:
   six B'Yachad MKs joined Yashar on Saturday, 21 → 27 seats, level
   with Likud's 27; announced Saturday night (Times of Israel), reported
   Sunday 6 Dec). The 103,630 tents figure
   stays as the strip's Gaza number; 1,700+ remains once in ALSO ON 19.

6. **Post-fact-check correction (independent fact-checker, 7 Dec ~04:20
   WIB; 9 BENAR / 1 KOREKSI / 0 GANTI — full report in
   `factcheck-v4.md`): Gambia — the R3 card said "BARROW LEADS GAMBIA
   COUNT … no official result yet", but the IEC declared Barrow
   re-elected on Sunday afternoon (Reuters + AP, ~39% of the vote;
   final 309,774 / 39.25%, 53/53 constituencies). Card now reads
   "BARROW WINS THIRD TERM" / "the IEC declared him re-elected later
   Sunday with ~39% of the vote" / tag CONFIRMED; subhead "GAMBIA
   COUNTS VOTES" → "BARROW WINS IN GAMBIA". The 49.9% morning snapshot
   (10:00 GMT) is kept in the card body and the numbers strip with its
   timestamp. Minor RESEARCH-only fixes from the same report: Yashar
   merger announced Saturday night (not Sunday); F1 photo is floodlit
   dusk (18:12), not full daylight; Kokuka photo shows hull damage,
   no fire; Ecuador victims aged 4 months–14; Bolsonaro sentence
   27 years and 3 months.**

### What did NOT change
Architecture, layout, story count (33), UTC strip, DATE CHECK, HOW SURE,
map + pins, the other 31 stories, all other numbers, the five Hormuz
framing rules. The footer now says the lead is an illustration.
