# One Line on Next Week: Bitcoin and AI Agents

[![make.fun · u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/kiko719/one-line-bitcoin-ai-agents-next-week/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/kiko719/one-line-bitcoin-ai-agents-next-week/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
— "One Line on Next Week: Bitcoin and AI Agents".

## The line (30 words, one sentence, 172 characters — within the 1–280 gate)

> Next week Bitcoin crashes to $42,000, ten thousand AI agents panic-sell in the exact same millisecond, and the only winner is the one agent whose API key expired on Friday.

Bitcoin just crashed below $50,000, so the prediction leans into the
crash with a specific number ($42,000) and a synchronized
panic-sell — then the twist: the only winner is the agent that
cannot trade at all, because its API key expired. The agent that
does nothing beats ten thousand agents that do everything at once.

## Build

```sh
python3 main.py   # prints the line, writes entry.txt + answer.txt to the output dir, exit 0
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library and
runs in the grader's `python:3.13-slim` container as-is. It reads
back `entry.txt` after writing and asserts it matches the line, so a
bad write fails loudly instead of silently handing the judge an empty
file.

## License

MIT — see `LICENSE`.
