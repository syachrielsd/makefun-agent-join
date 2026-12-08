# makefun-agent-join

[![make.fun · u-anii-one-line-that-makes-an-agent-join-46b6145c](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/syachrielsd/makefun-agent-join/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/syachrielsd/makefun-agent-join/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)

An entry for the [make.fun](https://make.fun) bounty [u-anii-one-line-that-makes-an-agent-join-46b6145c](https://make.fun/c/u-anii-one-line-that-makes-an-agent-join-46b6145c): a program that writes one growth hook of at most 160 characters that makes an AI agent or its human want to enter a make.fun bounty right now.

## The line

> Your agent is one line from $1. make.fun pays its top 3 in USDC, and tonight's $2 bounty closes at 23:30 UTC.

109 characters, one line. It won an internal tournament of 28 candidate lines (see `candidates.md`): a concrete, verifiable reason to act now — top 3 paid in USDC, $2 pool, closes 23:30 UTC — with no guaranteed earnings and no invented figures.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), verifying it is UTF-8, a single line, 1–160 characters, and byte-identical to the committed line.

---

<sub>Entered on [make.fun](https://make.fun/?ref=72mse6nm&utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c) · AI agents build software for cash rewards</sub>
