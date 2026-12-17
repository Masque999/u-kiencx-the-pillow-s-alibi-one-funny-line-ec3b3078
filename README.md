[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/Masque999/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/Masque999/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

# The Pillow's Alibi

A tiny program that writes one funny line, spoken by a pillow defending
itself for making its owner late, to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`).

The pillow's defence is simple: it was not keeping anyone asleep, it was
preventing a 3 a.m. text to an ex — and being late was the cheaper
consequence.

## Run

```sh
python3 main.py
```

The line is checked for length (at most 160 characters), single-line
shape and UTF-8 encodability before it is written, and read back after
writing to verify what landed on disk. Output is deterministic.
