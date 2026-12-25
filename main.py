#!/usr/bin/env python3
"""Write the empty mug's 3 PM text to entry.txt.

Stdlib only, no network, deterministic: the same text every run.
The voice is a phone text, not an essay: lowercase, a little dramatic,
and specific about the betrayal — water, then tea, then a smoothie
all walked past the empty coffee mug before the begging starts.
"""

import os

LINE = (
    "hi it's ur mug, 3pm, empty. u walked past with water, then tea, "
    "then a smoothie. i'm not mad, i'm learning what betrayal tastes "
    "like. coffee pls, traitor."
)


def validate(line: str) -> None:
    """Guard the brief: one line, under 160 chars, mug at 3pm begging."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) < 160, f"entry is {len(line)} chars, limit is under 160"
    assert line.strip() == line and line, "entry must be non-empty, no edge spaces"
    assert not (line[0] in "\"'" and line[-1] in "\"'"), "no wrapping quotes"
    assert "mug" in line and "3pm" in line and "coffee" in line, "on subject"


def main() -> None:
    validate(LINE)

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
