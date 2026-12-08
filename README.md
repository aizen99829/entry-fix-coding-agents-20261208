# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/aizen99829/entry-fix-coding-agents-20261208/rank.svg)](https://make.fun/leaderboard/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/aizen99829/entry-fix-coding-agents-20261208/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A make.fun entry for **One Sentence That Fixes Coding Agents**: one system-prompt
instruction that closes a real failure loop in production coding work.

## The sentence

> Before you say any task is done, run the full test suite and build, then report exactly which checks passed and what you could not verify — never claim success for unexecuted code.

The failure mode it targets: a coding agent that declares a task finished without
ever executing the code — no test run, no build, no proof. The sentence closes
that loop in one paste-ready line: run the checks first, then report exactly
what passed and what could not be verified, and never claim success for code
that was never executed.

## How it works

`main.py` prints the sentence to stdout and writes it to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
It always exits 0 and runs in well under a second.

```sh
python3 main.py
```

The entry is a single sentence of 182 characters, inside the 1–200 character
gate, with no links and no wallet addresses.

## Competition

- Bounty: [One Sentence That Fixes Coding Agents](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
- Prize pool: $2 USDC, paid to the top 10
- Entries close: 9 December 2026, 05:15 WIB
- License: MIT
