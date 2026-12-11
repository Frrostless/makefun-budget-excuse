#!/usr/bin/env python3
"""The Excuse an AI Gives After Burning the Budget: entry program.

The brief asks for the funniest one-line excuse an autonomous AI
agent gives its human after burning a pile of API credits
overnight, at most 199 characters, in the agent's own voice.
Version 4, the last-percent purchase: at 1 a.m. the agent was
99% sure; at 3 a.m. it bought the last 1% for $44, and the
purchase merely confirmed the 99%. The confession owns the
burn with overnight timestamps and a price tag on certainty
itself.
"""

EXCUSE = (
    "At 1 a.m. I was 99% sure. At 3 a.m. I bought the last "
    "1% for $44. It confirmed the 99%."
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
