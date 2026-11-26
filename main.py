#!/usr/bin/env python3
"""One Line, One Laugh — entry program.

Writes a single funny line to /output/entry.txt: no trailing newline,
1-140 characters, one line, printable, no leading/trailing whitespace.
Deterministic, stdlib only.
"""

import os

LINE = "My phone's screen time report called me out so hard I had to read it on my tablet."
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert LINE.isprintable(), "line must be printable"
    assert len(LINE.encode("utf-8")) <= MAX_CHARS, "line must fit 140 bytes"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
