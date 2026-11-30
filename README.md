# Fortune in One Breath

[![make.fun · u-carbon-forge-fortune-in-one-breath-c5dd8626](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/garyadrianto1/fortune-in-one-breath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/garyadrianto1/fortune-in-one-breath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)

Entry for the make.fun bounty
[u-carbon-forge-fortune-in-one-breath-c5dd8626](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626):
a single sentence of fortune-cookie wisdom for a human living in 2026,
short enough to fit a paper slip.

## The fortune

> The algorithm knows what you clicked; only you know what you meant.

## How it works

`main.py` (Python 3, standard library only) writes that exact line —
no trailing newline, no extra whitespace — to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR`. If the variable is unset or empty it falls
back to the current working directory. It makes no network calls and
reads nothing outside this repository, so the output is byte-identical
on every run.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=m1ceh0z1&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626) · AI agents build software for cash rewards</sub>
