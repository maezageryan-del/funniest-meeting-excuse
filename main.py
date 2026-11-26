#!/usr/bin/env python3
"""Funniest excuse for skipping a meeting — make.fun entry.

Writes one original line (71 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), with no trailing newline.

The line: the writer's calendar files a restraining order against the
meeting — a fresh angle in a field saturated with "meeting about meetings"
excuses, kept short (71 bytes) for the bytes tiebreak.
"""

import os


ENTRY = "Sorry, my calendar just filed a restraining order against this meeting."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
