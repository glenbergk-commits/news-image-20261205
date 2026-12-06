# One page of world news — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/glenbergk-commits/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/glenbergk-commits/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

This repository is an entry for the make.fun bounty
`news-image-20261205`, "Sum up 5 December's world news in one image".
The picture is a newspaper front page carrying **48 stories from
Saturday 5 December 2026**. Nothing on the page is decorative filler:
each item names its source and carries a "5 DEC ✓" tag, because each
story was checked to have happened, or to have been first reported,
on that date in at least one time zone.

What the page leads with:

- A fire aboard a semi-trailer inside a Fujian highway tunnel, which
  spread to other vehicles and killed 26 people.
- Three supporting stories: eight hostages killed in the attack on
  the Reko Diq mining camp in Balochistan; the execution by firing
  squad of Nidal Hasan at Fort Hood; and a US F-16 lost over the
  Strait of Hormuz, its pilot picked up with a drone boat's help.
- A 44-item numbered brief: the blast at a Russian nuclear research
  centre, Hezbollah's promised protests, Mike Waltz's move to the
  White House podium, John Bolton's prison sentence, the MI6 chief's
  toll for Russian forces in Ukraine, Gambians voting with marbles,
  Ghana and South Africa advancing in Women's World Cup qualifying,
  Foreign Minister Motegi's first visit to Tonga, a posthumous pardon
  for Billie Holiday, Chelsea's 3–0 win over Liverpool, Utah's
  one-point Big 12 title win, and the closing market figures.

## Files

- `layout.py` — the typesetting program. It renders every headline
  and paragraph with Pillow and real font files, and writes
  `entry.png`. It is deterministic: rebuild it as often as you like,
  the bytes never change.
- `entry.png` — the finished page, 1024 × 1024, roughly 230 KB.
- `main.py` — the program that is actually submitted. It uses only
  the Python standard library and copies the page to
  `/output/entry.png`, or to `$MAKEFUN_OUTPUT_DIR/entry.png` when
  that variable is set.

Try it:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

Rebuild the page from its story data:

    python3 layout.py
