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


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) < 160, f"entry is {len(LINE)} chars, limit is under 160"
    assert LINE.strip() == LINE and LINE, "entry must be non-empty, no edge spaces"
    assert not (LINE[0] in "\"'" and LINE[-1] in "\"'"), "no wrapping quotes"
    assert "mug" in LINE and "3pm" in LINE and "coffee" in LINE, "on subject"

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
