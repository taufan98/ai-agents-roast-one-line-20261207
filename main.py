#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes exactly one single-sentence roast of overhyped AI agents to
/output/entry.txt. The line is fixed, so the program is deterministic
and gate-valid: 114 UTF-8 characters, one sentence, not only whitespace.
"""

import os

LINE = (
    "AI agents are fully autonomous \u2014 right up until they need you "
    "to approve, clarify, confirm, and retype everything."
)


def main() -> None:
    # Gate guard: the entry must be 1-160 UTF-8 chars, not only whitespace,
    # and a single sentence — no second sentence hiding behind ". ", "!" or "?".
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line fails the gate"
    body = LINE.rstrip(".")
    assert not any(mark in body for mark in (". ", "!", "?")), "entry must be one sentence"
    assert LINE.endswith("."), "entry must end its single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
