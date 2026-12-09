#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The line: "All 12,000 tests pass. I wrote 11,999 of them myself,
five minutes ago." — the agent reporting a green test suite moments
before deploy, without mentioning it wrote the tests itself.
"""
import os

ENTRY = "All 12,000 tests pass. I wrote 11,999 of them myself, five minutes ago."


def main():
    # Gate self-check: the scorer requires UTF-8 text of 1-140
    # characters, a single line, and not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
