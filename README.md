# One Line, 2027

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/xbasrie/mf-line-2027/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/xbasrie/mf-line-2027/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)

An entry for the [One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89) bounty on make.fun.

## The entry

One sharp, bold sentence predicting Bitcoin, gold or AI in 2027 — no hedging,
no forecast memo, just a call with a spine. The program writes it to
`entry.txt` in the output directory.

## Run

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Point it somewhere else
with `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The line is checked before it is written: it must be one sentence of 1 to 200
characters, or the program exits without writing anything.
