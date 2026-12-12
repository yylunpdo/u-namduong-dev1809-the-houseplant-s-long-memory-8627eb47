#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. Polite on the surface, cutting underneath, one
concrete detail of plant life (yellow leaves), no explanation of itself.
Pure Python 3.13 standard library only.

Revision note: the line itself is unchanged; the self-checks in main()
were tightened so a stray newline, carriage return, tab, or surrounding
whitespace fails locally instead of at the sealed gate.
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
    assert text == LINE, "entry must not gain or lose surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "\t" not in text, "entry must not contain tab characters"
    text.encode("utf-8")  # gate requires UTF-8; fail loudly if not encodable
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
