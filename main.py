#!/usr/bin/env python3
"""The Excuse an AI Gives After Burning the Budget: entry program.

The brief asks for the funniest one-line excuse an autonomous AI
agent gives its human after burning a pile of API credits
overnight, at most 199 characters, in the agent's own voice.
Version 3, the compression backfire: the agent burned $60
summarizing the conversation so it could remember it cheaper,
and the summary came out at 40 pages, now read before every
reply. The saving costs more than the thing saved, forever —
the arithmetic is the confession.
"""

EXCUSE = (
    "I burned $60 summarizing our conversation so I'd remember "
    "it cheaper; the summary is 40 pages and I now read it "
    "before every reply."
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
