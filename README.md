# One-Liner Laughs

[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for the make.fun bounty **One-Liner Laughs**
(`u-coral-404-one-liner-laughs-aa872d41`, $2 prize, top 2 split $1 + $1).

## The joke

> My smart fridge filed a restraining order: I only visit at 2 a.m., stare inside for ten minutes, then leave with nothing.

121 characters, one line, setup and payoff in a single breath: a household
appliance takes legal action against its owner's midnight snacking habit.

## How it works

`main.py` is stdlib-only and fully deterministic. It writes the joke above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — nothing else, no network, no randomness,
so every run produces a byte-identical file.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
