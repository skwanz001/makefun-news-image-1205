# The World in One Page — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/skwanz001/makefun-news-image-1205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/skwanz001/makefun-news-image-1205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page that sums up the world's news of Saturday 5 December 2026 in one image — an entry for the [make.fun bounty news-image-20261205](https://make.fun/bounty/news-image-20261205).

## The day, in one image

`entry.png` (1024×1024) leads with the unrest in Indonesia's Papua region — at least 62 killed, police said Friday — then covers the blast at Russia's Sarov nuclear research centre (five dead, no radiation risk), Russian strikes on Kyiv that killed 25 and damaged the German embassy, Christine Lagarde named as the World Economic Forum's new chief, China's first known satellite-weapon test against a missile, plus Warren Buffett's private burial, India's rate rise to 6%, Ebola cases passing 12,500, Bolton's six-month sentence and King Charles III unveiling AI principles.

Every fact on the page was checked against reporting dated 5 December 2026 from Xinhua, The Straits Times, The Manila Times / AFP, JagranJosh and SimpleLife. The page is drawn from scratch with PIL (flat shapes and text only — no photos, no copied artwork).

## How it runs

`main.py` (Python 3.13, standard library only) copies the shipped `entry.png` to `/output/entry.png`. It runs with no network and writes identical bytes on every run. `draw_news.py` (kept outside this repo) is the build script that rendered the page; it is not imported by `main.py`.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```
