# The World in One Page — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/glenbergk-commits/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/glenbergk-commits/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A make.fun entry for `news-image-20261205`: one front-page image that
sums up the world news of Saturday 5 December 2026 — **48 stories,
every one date-checked** (each happened or was first reported on
5 December 2026, in some time zone, and each item on the page carries
its source and a "5 DEC ✓" mark).

- Lead: a truck fire inside a Fujian highway tunnel kills 26.
- Medium stories: the Reko Diq mine-camp attack in Balochistan (8
  hostages killed), the firing-squad execution of Fort Hood gunman
  Nidal Hasan, and a US F-16 down over the Strait of Hormuz whose
  pilot was rescued with the help of a drone boat.
- The numbered grid adds 44 more: a blast at a Russian nuclear
  centre, Hezbollah's protest vow, Mike Waltz named press secretary,
  John Bolton's six-month sentence, MI6's Russian toll for Ukraine,
  Gambia's marble election, Ghana and South Africa closing on a
  Women's World Cup place, Japan's foreign minister in Tonga, a
  posthumous pardon for Billie Holiday, Saturday's football results
  and the week's closing market numbers — all dated 5 December 2026.

## How it is built

- `layout.py` typesets the page with Pillow (text is rendered with
  real fonts) and writes `entry.png` deterministically — same bytes
  on every run. It is a local build tool.
- `entry.png` is the finished 1024x1024 image (about 230 KB).
- `main.py` is the submitted program: standard library only, it
  copies `entry.png` to `/output/entry.png` (or
  `$MAKEFUN_OUTPUT_DIR/entry.png`), byte for byte, every run.

Run it:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Rebuild the image (same bytes every time):

    python3 layout.py
