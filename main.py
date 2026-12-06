#!/usr/bin/env python3
"""The Friday Ship Lie-Off — entry program.

Writes one line (<=140 chars): the most convincing lie a developer tells
themselves right before shipping on a Friday.

The lie lives in the release notes: the "known issues" field says none,
because all twelve issues were moved to the internal doc nobody opens on
a Friday. Artifact-first premise (release-notes field + internal doc),
a tally (12), and the biggest laugh in the final clause.
"""

import os
import sys

ENTRY = (
    "Known issues: none \u2014 I moved all 12 to the internal doc, "
    "and nobody opens that on a Friday."
)

MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification: the gate checks UTF-8 text of 1-140 chars,
    # not only whitespace, on a single line.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    if not (1 <= len(text) <= MAX_CHARS):
        print(f"FAIL: entry is {len(text)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text.strip() == "":
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        # The program writes no trailing newline, so any line break
        # means the entry is not one line.
        print("FAIL: entry is not a single line", file=sys.stderr)
        return 1

    print(f"OK: entry.txt written ({len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
