#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents to /output/entry.txt
(at most 160 characters).
"""
import os

ENTRY = (
    "AI agents promise to replace your whole team, then beg you to approve every "
    "step like an intern with a god complex, a loading spinner, and your password."
)


def main():
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
