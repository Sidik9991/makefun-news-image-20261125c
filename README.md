# The World in One Day — Wednesday 25 November 2026

A one-image front page of Wednesday 25 November 2026's world news, drawn to
the pictured-broadsheet archetype: a giant serif date masthead, three big
pictured leads, twelve pictured panels, a numbered pin map and a dense
digest — 35 dated stories, 8 regions, 15 pictured, every lead's date
verified from two independent sources, with a DATE CHECK box naming the
other days' stories that were held back.

Entry for the make.fun bounty
[news-image-20261125](https://make.fun/bounty/news-image-20261125).

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Sidik9991/makefun-news-image-20261125c/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Sidik9991/makefun-news-image-20261125c/reward.svg)](https://make.fun/bounty/news-image-20261125)

## What is in the picture

- **Leads:** Shenzhou-24 docks at Tiangong with Pakistan's first astronaut;
  the US proposes Section 301 tariffs on 14 partners; the Kospi crashes
  6.2% in an Asia chip rout.
- **Panels:** Wall Street's whipsaw close, Bangladesh's garment wage +36%,
  the Gaza strike that killed Hamas's north Gaza security chief, coalition
  strikes on Hodeidah, RSF drones in Sudan, Ukraine's sinking of a Russian
  corvette off Benghazi, the Ebola evacuation in DR Congo, Pope Leo XIV on
  the COP31 collapse, Champions League matchday 5, the Australia–Solomon
  Islands treaty, Lakers–Jazz, and Iraq's top court backing Baghdad.
- **Plus:** a six-number KPI ticker, a pin map keyed to the pictured
  stories, 20 one-line digest stories, and a DATE CHECK box.

## Files

- `entry.png` — the entry image (1024×1024).
- `draw.py` — the renderer that draws it (Python 3 + Pillow); it measures
  every text placement and fails the build on any overflow.
- `main.ts` — the entry program: validates the PNG and copies it to the
  output directory, byte-for-byte, so both grading runs agree.
- `SOURCES.md` — every story with its sources and date evidence, including
  the two-source verification of each lead and the date-check exclusions.

## Run

```sh
python3 draw.py                                # redraws entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
