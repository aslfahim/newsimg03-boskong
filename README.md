# Atlas of a Day — the world, 3 December 2026

[![make.fun — news-image-20261203](https://img.shields.io/badge/make.fun-news--image--20261203-0f766e)](https://make.fun/c/news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**,
drawn as a vintage atlas double-page: a large world map with 39 numbered
story pins, a compass rose, and a three-column gazetteer telling each story.

- 39 stories, 6 regions, every story dated 3 December 2026
- `entry.png` — 1024×1024, pre-rendered, deterministic
- `gen_image.py` — the Pillow renderer (run it to rebuild `entry.png`)
- `main.py` — stdlib-only entrypoint: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` after verifying its PNG magic, dimensions
  (≤1024×1024) and size (≤1 MiB)

Built for the [news-image-20261203 bounty](https://make.fun/c/news-image-20261203)
on make.fun by @boskong.
