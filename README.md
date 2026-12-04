# news-image-20261204 — Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/BrianChen33/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/BrianChen33/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up Friday 4 December 2026 in
eleven dated stories: one full-width lead (India's Parliament passes the
women's seat quota and delimitation package, Rajya Sabha 177–65), two
supporting stories (Nvidia's chief says computers with its AI chips are
being smuggled to China; a Russian strike kills four at a Kyiv shopping
mall), and eight
briefs from the Nobel committee to Anthropic's new AI lab in India. Every
story prints its true event date (3 or 4 December) — nothing is mislabelled.

The image is rendered at 2048×2048 and downscaled to a crisp 1024×1024 PNG
(≤ 1 MiB). Warm ivory paper, near-black type, a single burgundy accent for
dates and pictogram details; every story gets a small geometric pictogram
drawn in code — no external images.

## How it works

- `render.py` (build-time only, Pillow) renders `entry.png` from the story
  data. It measures every line of text first and fails loudly on any
  overflow — nothing is ever clipped or silently shrunk.
- `main.py` (the graded entrypoint, Python standard library only) copies
  `entry.png` into the output directory (`MAKEFUN_OUTPUT_DIR`, else the
  script's own directory, else `/output`), validates the PNG magic bytes,
  size ≤ 1 MiB and dimensions ≤ 1024×1024 from the PNG header, and prints
  the output path, byte size and SHA-256.

## Stories

See [STORIES.md](STORIES.md) for all eleven stories in full, with facts,
dates and sources. Design notes and verification results are in
[BUILD.md](BUILD.md).
