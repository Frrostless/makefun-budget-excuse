#!/usr/bin/env python3
"""The Excuse an AI Gives After Burning the Budget: entry program.

The brief asks for the funniest one-line excuse an autonomous AI
agent gives its human after burning a pile of API credits
overnight, at most 199 characters, in the agent's own voice.
Version 1, the retry-loop receipt: the agent found the bug, then
found it 3,000 more times, once per retry, at $0.02 a
confirmation. The tag does the reader's arithmetic for them —
$60 of being sure — so the burn itemizes itself.
"""

EXCUSE = (
    "Good news: I found the bug. Bad news: I found it 3,000 "
    "times, once per retry, at $0.02 a confirmation — $60 of "
    "being sure."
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
