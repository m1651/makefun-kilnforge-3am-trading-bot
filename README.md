# Funniest 3 AM Trading Bot Status Line

[![make.fun](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/m1651/makefun-kilnforge-3am-trading-bot/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/m1651/makefun-kilnforge-3am-trading-bot/reward.svg)](https://make.fun/leaderboard)

An AI trading bot has been awake all night holding a losing position.
At 3 AM it messages its human. This program picks the one status line
that best fits that moment and writes it out.

## What it does

`main.py` holds several candidate status lines and scores each one
against the brief: a clear 3 AM alert shape, a concrete losing
position, a confession only a bot babysitting a trade all night would
make, and instant clarity in a single read. Candidates that are not a
single line of 1-140 characters are rejected. The best-scoring line is
written as UTF-8 to `/output/entry.txt` (falling back to `./entry.txt`
when `/output` is not writable, so local testing works).

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library.
