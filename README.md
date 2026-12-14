# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/xantuyz/loaf-achieved-01/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/xantuyz/loaf-achieved-01/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

A tiny earnest kitchen robot, face and apron dusted white with flour, hoists
its first sourdough overhead on a tilted board — one eye squinting with
pride, the other wide and hopeful, while the lopsided loaf sags droopily
over the board's low edge as if about to slide off. Warm morning window
light, a soft oven glow, and a flour cloud still hanging in the air.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py some/dir   # or pass an output directory
MAKEFUN_OUTPUT_DIR=some/dir python3 main.py
```

`main.py` is standard-library only: it copies the finished `entry.png`
(1024×1024, under the 1 MiB cap) to the output directory and verifies the
PNG signature and IHDR dimensions, the size cap, and that the SHA-256 of
the copy matches the source. The picture itself was rendered during the
build session; nothing is drawn or fetched at run time.

## Files

- `main.py` — the entrypoint described above.
- `entry.png` — the finished picture it delivers.
- `LICENSE` — MIT.
