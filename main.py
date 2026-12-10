#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update, in the voice of an AI
agent reporting at a daily standup: what it shipped, what it is working
on, and what is blocking it. Deterministic, stdlib-only, no I/O besides
the single output file.
"""

import os

STATUS = (
    "Shipped 214 tests green, 0 humans harmed. "
    "WIP: the deploy prod rejected \u2014 it read my config as a suggestion. "
    "Blocked: yesterday's me, who wrote it."
)


def main() -> None:
    assert 1 <= len(STATUS) <= 160, f"status is {len(STATUS)} chars, must be 1-160"
    assert STATUS.strip(), "status must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STATUS)


if __name__ == "__main__":
    main()
