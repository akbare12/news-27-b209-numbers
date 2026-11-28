# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b209-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b209-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

**36 stories · 5 regions · one front page.** Friday 27 November 2026, summed up in a single 1024×1024 image: Russia launches 155 drones at Ukraine overnight, Chinese stocks jump 4.2% (their biggest gain in two years), and New Zealand's official count leaves parliament deadlocked 65–65 — no bloc reaches 66, so Opportunity (7 seats) decides who governs.

## What's on the page

- **Giant serif date** — "Friday 27 November 2026", the largest text on the page.
- **Numbers strip** — 155 drones launched · 110 downed · 27 sites hit · €45BN EU loan blocked · 65-65 NZ deadlock · $97.71 Brent.
- **3 heroes** — Drone 155 → China +4.2% → NZ 65-65, each with a drawn scene, deck and WHY IT MATTERS.
- **12 cards (4×3)** — EU summit no-deal, Hormuz/Brent, Zelenskyy on the BBC, the Thanksgiving storm, Nvidia chips in China, the next ECB president, Mecca pact talks, the Latvia drone, Yefremov, the Sevastopol blackout, Canary arrivals, Russian sabotage +16%.
- **World map** — dotted/tan continents with numbered pins at the verified cities.
- **ALSO 16–36** — 21 more dated briefs, each with a literal C / R / CL / OFF badge.
- **DATE CHECK (red border)** — stories deliberately left out because they are not 27 Nov (Gaza 26 Nov, Houthi Aramco 26 Nov, US drone 25 Nov, US blackout 25 Nov, Mecca pact 25 Nov, Ebola 25 Nov) plus Not yet: COP31 final vote, NZ government formation, EU summit 17–18 Dec.
- **THE DAY IN UTC** — one verified timestamp only: 01:00 NZ official count (14:00 NZDT).
- **HOW SURE legend** — OFFICIAL = authority on the record · C = CONFIRMED (2+ outlets) · R = REPORTED (1 outlet) · CL = CLAIM (one side, unverified).

## Verification

- `python3 gen.py` renders `entry.png` (1024×1024, ≤ 1 MiB) and asserts: 36 stories, hero art ≥ 85 px, card art ≥ 45 px and ≥ 45% of card height, map pins at verified city coordinates with no collisions, DATE CHECK in a red-bordered box.
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out dir, read-only repo copy): `main.py` exits 0, output `entry.png` is byte-identical and mode 0644, readable by other users.

## How it is built

`gen.py` (Pillow, build time only) draws every scene, the map and all text and writes `entry.png` (1024×1024, ≤ 1 MiB). `main.py` is standard-library only: it copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` with `shutil.copyfile` and chmods the destination file 0644 — no temp files, no folder chmod, so the grader can read the output as any user.

Sources: AP · Reuters · AFP · BBC · RNZ · Kyiv Post · Brief Daily · OpenChronicle · Electoral Commission NZ. Scenes are drawn illustrations, not photographs.
