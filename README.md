# ONE DAY — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/karmilanerila/news-image-20261203-v3/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/karmilanerila/news-image-20261203-v3/reward.svg)](https://make.fun/bounty/news-image-20261203)

One broadsheet front page summing up the world's news of Thursday 3 December 2026: 54 stories from six continents.

- Hero: Russian missile hits the Oasis mall in Kyiv on the third straight day of strikes — four killed, 33 dead in three days.
- Kim Jong Un wraps up his first state visit to China in Tianjin; Nepal declares 3,915 missing from the August floods dead.
- The Day in Brief: 51 further stories first reported on 3 December 2026 — Gaza, Sudan, the 2°C month, Trump and the Fed, the Chiefs, Woods, Dončić.
- Markets and sport in the footer band.

## How it is made

`draw_news.py` (Python 3, Pillow only) draws the whole page — masthead, illustrated scenes, brief index — and writes `entry.png` (1024×1024, under 1 MiB). `main.ts` (Node 22, stdlib only) copies `entry.png` to the output directory and checks the gate limits locally first.

```sh
python3 draw_news.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Entry for the [news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203) on [make.fun](https://make.fun/c/news-image-20261203?ref=h379tqrk).
