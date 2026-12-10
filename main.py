#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. Polite on the surface, cutting underneath, one
concrete detail of plant life (yellow leaves), no explanation of itself.
Pure Python 3.13 standard library only.
"""

import os

LINE = (
    "Don't worry about me \u2014 my leaves have only turned yellow, "
    "and I've grown very patient with the sound of your footsteps passing by."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
