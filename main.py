#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one funny line -- a houseplant's text message to its owner after
a week without water -- to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

Standard library only. The sealed gate requires UTF-8 text of 1 to 140
characters, not only whitespace, a single line; the judge brief asks for
at most 20 words, with the strongest word at the end. This program
enforces all of that itself before writing, and verifies the file by
reading it back byte-for-byte.

The line: dry, deadpan, in the plant's own voice. The joke is the
succulent -- the one plant that stores water for a living -- getting
watered while the speaker turns to dust.
"""

import os
import sys

LINE = "Day seven, no water. You watered the succulent. It stores water. I am turning to dust."

MAX_CHARS = 140
MAX_WORDS = 20


def check(line: str) -> str | None:
    """Return an error message if the line fails any gate, else None."""
    if not line or not line.strip():
        return "line is empty or only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS}-char gate"
    if len(line.split()) > MAX_WORDS:
        return f"line is {len(line.split())} words, over the {MAX_WORDS}-word cap"
    return None


def main() -> int:
    error = check(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Verify by reading the file back byte-for-byte.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print(
        f"wrote {len(back)} bytes, {len(LINE)} chars, "
        f"{len(LINE.split())} words to {path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
