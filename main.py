#!/usr/bin/env python3
"""Invent a Word We Need — make.fun entry (pure stdlib).

Writes one invented word plus its one-line definition to /output/entry.txt.
The word: "miswave" — waving back at a stranger who was waving at the
person behind you. A small, universal moment English has no word for:
the wave is already out before you realise it was never meant for you.
"""

import os

ENTRY = "Miswave \u2014 waving back at a stranger who was waving at the person behind you."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
