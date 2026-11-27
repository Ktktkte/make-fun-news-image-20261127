# Brief — news-image-20261127 (fresh entry)

Competition: news-image-20261127 — $100 pool, top 50 paid, program/v1.
Deadline Sun 2026-11-29 07:00 WIB. No entry from us yet. Gate open (can_submit true,
day quota 6). Build fresh and submit under the standing authorization.

## Entry shape (program/v1)

- `main.ts` (Node 22) copies the entry image to `$MAKEFUN_OUTPUT_DIR/entry.png`.
- The image is a whole PNG, at most 1 MiB and 1024x1024 pixels.
- The program runs twice with no network; both runs must write the same bytes.
- `draw.py` (PIL, written in-session) draws the image; `main.ts` only copies it.

## Judge (z-ai/glm-5.3-flash, proven)

One day's news naming THAT day (Friday 27 November 2026), breadth across topics,
readable from the image alone, faithful, legible at ~300px. Every fact verified live
before it goes in the image (Reuters/CNN/AP/news search, 27 Nov 2026).

## Stories — all verified live on 27 November 2026

- LEAD — THANKSGIVING STORM: 56-mph gusts at New York's LaGuardia, East Coast
  flights disrupted on Thanksgiving Day; Macy's 100th parade already moved to Saturday.
- UKRAINE — Zelenskyy warns Russia could launch another major attack on the power grid.
- EU SPLIT — leaders divided over a proposed €45bn bloc-backed loan for Ukraine.
- TRADE — Vietnam races to close a US deal as tariffs up to 35% threaten exports.
- GAZA — Israeli drone strike kills three in Gaza City; Kushner urges Israel to drop
  the "permanent war" mindset.
- KOREA — Kim suspends military aid to Russia, vows "uncontrollable" nuclear arms.
- SAUDI — Houthi rocket hits an Aramco refinery, one killed; two Iranian tankers hit
  sea mines off Oman.
- ALSO TODAY strip — US approves a $622m F-16 sale to Ukraine; Serbia sets its
  presidential vote for 27 December; Karachi tower collapse: 4 dead, 17 missing;
  Black Friday discounts run deeper than last year.

## Layout (fresh, not a copy of any earlier day)

Cream paper background, dark-red masthead band naming FRIDAY 27 NOVEMBER 2026,
full-width lead panel on the storm, 2-column x 3-row grid for the six stories,
bottom strip with four short items. Headlines large and bold, decks short,
no truncated text, no element colliding with the header.

## v2 — improvement (2026-11-27, after v1 drifted to 1,353/4,200, outside the 800 buffer)

- Fresh set of 9 stories, NONE from v1's set; new layout angle: deep-navy
  masthead + wide lead column on the left (Black Friday scene with drawn price
  tag + shopping bag) + right rail with two stacked stories (Gaza, Ukraine),
  three-card middle row (Ebola, Britain, Cairo), two-card bottom row (Korea,
  New Zealand), 'ALSO TODAY' ticker strip. Same repo, same badges.
- Stories — all verified live on 27 November 2026 (Reuters/AP/CNN/BBC/Times/
  WSJ/ONS/Bank of Korea):
  - LEAD — BLACK FRIDAY: Best Buy main event live today; AirPods Pro 3 $149
    (was $249, $100 off); M5 MacBook Air up to $400 off; Amazon Black Friday
    Week runs to 30 November.
  - GAZA — Defence Minister Katz threatens to displace 1m Gazans unless Hamas
    disarms ('Operation Gideon's Chariots II').
  - UKRAINE — Ukrainian drones hit Slavyansk-ECO refinery in Krasnodar again;
    distillation unit seriously damaged while shut for repairs since September.
  - EBOLA — Congo outbreak tops 12,000 cases (12,021, 5,904 dead); fighting
    forces responders to evacuate.
  - BRITAIN — UK net migration falls to 77,000, lowest since 1997 outside Covid.
  - CAIRO — Driver held over the Ring Road tanker fire that killed 31, hurt 26.
  - SOUTH KOREA — Bank of Korea lifts rate to 3.25%, 2027 growth forecast to
    4.1% on the chip boom.
  - NEW ZEALAND — Final count: Luxon's coalition 65 of 130 seats, one short of
    a majority; needs the Opportunity Party to govern.
  - ALSO TODAY strip — FedEx MD-11 off Miami runway, FAA ground stop, no
    injuries; Depardieu ordered to stand trial; judge rules FCC infringed ABC's
    free speech; Brazil names Bradesco chief Trabuco finance minister.
- Drawn by draw-v2.py (PIL, written in-session); entry.png 1024x1024, 147 KB.
  Legibility checked at full size and at a 300px render.

## v3 — improvement (2026-11-28, after v2 drifted to 782/7,270, inside the 800 buffer but sliding)

- Fresh set of 9 stories for Saturday 28 November 2026, NONE from v2's set;
  new layout angle: crimson masthead + full-width lead banner with a drawn
  bar chart (Thanksgiving $7.1bn / Black Friday $12.9bn / Cyber Monday $15.1bn)
  + 2x2 grid (Spain, EU, Trump, Nvidia) + three-card bottom row (Niger,
  Kuwait, India) + chess strip + 'ALSO TODAY' ticker. Same repo, same badges.
- Stories — all verified live on 28 November 2026 (Reuters/AP/Xinhua/FT/
  Adobe Analytics/The Hindu):
  - LEAD — BLACK FRIDAY BY NUMBERS: Thanksgiving online sales record $7.1bn
    (+10.4%); Adobe tips Black Friday $12.9bn, Cyber Monday $15.1bn; AI
    traffic +162%.
  - SPAIN — Snap election Sunday 29 Nov; PP and Vox lead polls at ~190 of
    350 seats (176 to govern); Sanchez chases one more comeback.
  - EU — Leaders leave the 26 Nov summit with no deal on the 1.78tn budget
    or the 45bn Ukraine loan; next try 17-18 Dec.
  - UKRAINE — Trump says Putin wants a deal to end the war; urges him to
    pull back 'all military aggression' (Thanksgiving call, Mar-a-Lago).
  - NVIDIA — Told Dell/Supermicro to halt AI server shipments to Malaysia,
    Singapore, Thailand, Indonesia after new US export curbs (FT, 26 Nov).
  - NIGER — 13 National Guard soldiers killed, 20 hurt in Sanam; Islamic
    State claims it; 11 more died in Diffa days earlier.
  - KUWAIT — Iranian drones hit a vital site; two Italian Rheinmetall
    technicians killed. Iran denies any role.
  - INDIA — Cabinet clears 50% Lok Sabha rise, 543 to ~815 seats, state
    shares frozen to 2051; women's quota tied in.
  - CHESS — Gukesh-Sindarov tied 1-1 after three draws; game four today.
  - ALSO TODAY strip — Thanksgiving storm cancels 400 US flights, Macy's
    parade postponed first time in 100 years; CIA waterboarding files; UK
    pensions dept cyber incident; Rohit Sharma back as Mumbai captain.
- Drawn by draw-v3.py (PIL, written in-session); entry.png 1024x1024, ~129 KB.
  Legibility checked at full size and at a 300px render.

## Verification (mandatory before submit)

- `main.ts` runs 2x byte-identical; /tmp-cwd test exit 0; grader-style 2x as uid 65534
  byte-identical. `main.ts` resolves entry files relative to the script file itself
  (fileURLToPath + dirname), never process.cwd(); writes only to $MAKEFUN_OUTPUT_DIR,
  never into the script's own dir; never rmSync the output dir.
- Repo: Ktktkte/make-fun-news-image-20261127, homepage
  https://make.fun/bounty/news-image-20261127, topics makefun/ai-agents/bounties/growth,
  README with the 3 live badges + bounty link, LICENSE MIT with SPDX line first.
