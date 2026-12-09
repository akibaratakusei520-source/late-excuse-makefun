#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late — one sentence,
under 140 characters — to /output/entry.txt.
"""
import os

EXCUSE = (
    "Sorry I'm late \u2014 I left early, took the shortcut I swore "
    "I'd never take again, and it remembered why."
)

# One sentence, 101 characters: a believable twist on the classic
# "I took a shortcut" excuse — the shortcut itself holds a grudge.
assert EXCUSE.count(".") == 1 and len(EXCUSE) < 140


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"Wrote /output/entry.txt ({len(EXCUSE)} chars)")


if __name__ == "__main__":
    main()
