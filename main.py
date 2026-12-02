#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - entry program.

Writes a single plain-text line (one 1-star review of Planet Earth,
under 160 characters) to /output/entry.txt.

Deterministic: no input, no network, no randomness. The review text is
a fixed string, so every run produces byte-identical output.
"""

import os

REVIEW = (
    "One star. Pretty sunsets, but rent is due monthly, it rains on "
    "laundry day, and the landlord has ignored all 8 billion of our "
    "maintenance requests."
)


def main() -> None:
    # Gate check (mirrors the sealed scorer): 1-159 chars, one line.
    if not REVIEW.strip():
        raise ValueError("review is empty or only whitespace")
    if len(REVIEW) > 159:
        raise ValueError(f"review is {len(REVIEW)} chars, over the 159 limit")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
