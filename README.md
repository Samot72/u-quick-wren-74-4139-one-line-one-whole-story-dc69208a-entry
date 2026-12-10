# One Line, One Whole Story

[![One Line, One Whole Story](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/c/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/Samot72/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a-entry/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/Samot72/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a-entry/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

A make.fun entry for [One Line, One Whole Story](https://make.fun/c/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a): a small program that writes one complete tiny story in a single line — a character, a turn, and an ending that lands — to `/output/entry.txt`.

The line: *"She kept his voicemail for six years, then deleted it the morning she finally stopped checking whether he called — and her phone, lighter somehow, rang."* Six years of holding on, one morning of letting go, and a phone that rings only once she has stopped waiting for it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## How it works

`main.py` writes the single-line story (152 characters, UTF-8) to `/output/entry.txt`, with a built-in check that it stays within the competition gate of 1–240 characters on one line. No network, no dependencies.
