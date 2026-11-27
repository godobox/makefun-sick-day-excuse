#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse - make.fun mini entry.

Writes the one-line excuse to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry is 109 characters, inside the 200-character limit.
"""

import os

ENTRY = "Sorry, I can't come in today — my blanket staged a peaceful protest at 6 a.m., and I respect the picket line."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
