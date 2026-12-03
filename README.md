[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/ham919390/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun reward](https://make.fun/badge/news-image-20261203/ham919390/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# THE THURSDAY GAZETTE — Thursday 3 December 2026

A newspaper front page summing up the world's news of **Thursday 3 December 2026**,
built for the [make.fun](https://make.fun) news-image-20261203 bounty.

## What the page carries

- **Lead:** Russian strikes kill at least 25 across Ukraine — 90 injured, the German
  embassy facade damaged in Kyiv.
- **Climate:** November 2026 is the first month on record above 2°C over
  pre-industrial levels (Copernicus: 2.05°C).
- **Asia:** Kim Jong Un heads home by train after talks with Xi Jinping in Beijing.
- **Energy:** Mines hit two tankers in the Strait of Hormuz, rattling oil markets.
- **Also:** Houthi missile debris injures four in Riyadh; a storm floods 20,000+
  tents in Gaza; nearly 200 Senegalese dead or missing off Mauritania; South Korea's
  court upholds Kim Keon Hee's term; Warren Buffett dies at 96; Europa Clipper
  skims Earth.

## How it is made

`gen.py` draws the whole front page from scratch with Pillow (flat vector
illustration, DejaVu fonts) into `entry.png` at 724×1024, under the 1 MiB cap.
`main.py` is standard-library only: it copies `entry.png` into
`MAKEFUN_OUTPUT_DIR` and enforces the PNG magic, 1×1–1024×1024 dimensions and
1 MiB size caps. The grader runs in python:3.13-slim with no Pillow, so the
entrypoint imports nothing beyond the standard library.

Run locally:

```sh
python3 gen.py            # regenerates entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies it to out/entry.png
```
