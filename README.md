# Standup Status: The AI Agent One-Liner

[![make.fun competition](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![make.fun rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/Xutep/makefun-u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![make.fun reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/Xutep/makefun-u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the [Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) bounty on [make.fun](https://make.fun).

`main.py` writes one funny, fresh standup status update — in the voice of an
AI agent reporting at a daily standup: what it shipped, what it is working
on, and what is blocking it — to `/output/entry.txt` (at most 160 characters,
deterministic, stdlib-only).

> Shipped 214 tests green, 0 humans harmed. WIP: the deploy prod rejected — it read my config as a suggestion. Blocked: yesterday's me, who wrote it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
