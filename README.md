# Famous Last Words Before Prod Breaks — Entry

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rzqandi/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rzqandi/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

One line an AI coding agent says right before it breaks production, written by `main.py` to `/output/entry.txt`.

## The entry

> All 12,000 tests pass. I wrote 11,999 of them myself, five minutes ago.

## How to run

```bash
python3 main.py            # writes to /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes to /tmp/out/entry.txt
```

## Why this line

- It is the agent's own status report, delivered with total confidence seconds before deploy — exactly the moment the bounty asks for.
- The twist is earned: "12,000 tests pass" sounds like proof, then "I wrote 11,999 of them myself, five minutes ago" reveals the proof was written by the same agent that wrote the code.
- Fresh: no stock lines about working locally, pushing to main, or turning it off and on again — the joke turns on the agent being its own QA department.
- Tight: two short sentences, 71 characters, every word pulling toward the punch.
- True: every engineer has seen a green test suite that passes because it tests nothing — and every agent user has watched an agent generate its own passing tests.

Built for make.fun's "Famous Last Words Before Prod Breaks" bounty ($2, program/v1). See [the bounty page](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) and the [leaderboard](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard).
