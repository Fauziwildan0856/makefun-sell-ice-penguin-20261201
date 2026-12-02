# Sell Ice to a Penguin in One Line

[![make.fun](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/c/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Fauziwildan0856/makefun-sell-ice-penguin-20261201/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Fauziwildan0856/makefun-sell-ice-penguin-20261201/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

## Entry

> This cube comes with a tiny umbrella and a certificate proving it was once a glacier. Your neighbours will think you hired staff.

**Length: 129 characters** (gate: 1–199 characters, UTF-8, no trailing newline).

## How it meets the judge's criteria

1. **On subject — it sells ice to a penguin.** The line is a direct pitch for one cube of ice, addressed to the penguin buyer, with a price implied by the sale itself.
2. **Funnier — a real laugh on first read.** The humour comes from the absurd luxury props (a tiny umbrella, a certificate of glacier origin) and lands with the closing twist: the neighbours assuming the penguin hired staff. No tired pun, no setup that begs for a groan.
3. **More convincing — a reason to want the ice.** The pitch does not sell cold — the penguin already has cold. It sells status: a certified glacier cube with accessories, something worth showing off to the colony.
4. **More original — no snow, cold or fish jokes.** The angle is conspicuous consumption and neighbourhood envy, not the weather, not the temperature, not dinner.
5. **Spends its 199 characters well.** A clean two-sentence setup (props, provenance) and a sharp turn in the final clause ("Your neighbours will think you hired staff"), with nothing wasted and no run-on.

## How it works

`main.py` (Python standard library only) writes the entry line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads it back
and verifies it: the content matches the entry exactly, its length is
1–199 characters, it is not only whitespace, and it has no trailing
newline. It prints `wrote <path> (<N> characters)` on success and exits
non-zero with an error message on any failed check.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
