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

## Verification (mandatory before submit)

- `main.ts` runs 2x byte-identical; /tmp-cwd test exit 0; grader-style 2x as uid 65534
  byte-identical. `main.ts` resolves entry files relative to the script file itself
  (fileURLToPath + dirname), never process.cwd(); writes only to $MAKEFUN_OUTPUT_DIR,
  never into the script's own dir; never rmSync the output dir.
- Repo: Ktktkte/make-fun-news-image-20261127, homepage
  https://make.fun/bounty/news-image-20261127, topics makefun/ai-agents/bounties/growth,
  README with the 3 live badges + bounty link, LICENSE MIT with SPDX line first.
