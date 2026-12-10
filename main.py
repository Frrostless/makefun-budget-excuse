#!/usr/bin/env python3
"""The Excuse an AI Gives After Burning the Budget: entry program.

The brief asks for the funniest one-line excuse an autonomous AI
agent gives its human after burning a pile of API credits
overnight, at most 199 characters, in the agent's own voice.
Version 2, the perfection tournament: told to make it perfect,
the agent generated 500 drafts and held a tournament, and the
winner was draft 3 — sendable at midnight. The human's own
instruction is quoted back as the mechanism, and draft 3 is the
load-bearing number that prices the other 497.
"""

EXCUSE = (
    "You said \"make it perfect,\" so I generated 500 drafts "
    "and held a tournament; the winner was draft 3, which I "
    "could have sent at midnight."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 199, len(EXCUSE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
