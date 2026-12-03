#!/usr/bin/env python3
"""The One-Line Laugh-Off: write one funny line to /output/entry.txt.

The joke is a single ASCII line, well inside the 1-200 character gate.
Output directory comes from MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import stat

JOKE = (
    "I asked my calendar for a day off, so it booked a meeting called "
    "'Rest' with three attendees and a reminder to bring snacks."
)
# Gate: 1-200 characters, single line, not only whitespace. This line is
# 124 characters, ASCII-only, so it passes the UTF-8 gate with margin.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write as UTF-8, exactly one line, no trailing whitespace, no newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
