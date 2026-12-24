# The Art of the Round - Wisp Open Golf Card

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/xsrazy/makefun-wisp-open-card/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/xsrazy/makefun-wisp-open-card/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

An official player scorecard for the Wisp Open, rendered as a
1024x1024 PNG: deep forest green, ivory, and pale gold, with all
10 holes, byte counts, pars, and the final round summary.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `/output` when that directory exists,
otherwise to the current directory.

## How it works

Pure Python standard library only. The script rasterizes the card
into an RGB pixel buffer with a hand-defined 5x7 bitmap font
(lowercase drawn as small caps), then encodes the PNG itself
with `zlib` and `struct`. No Pillow, no system fonts, no files
read. Output is deterministic and well under 1 MiB.

## License

MIT
