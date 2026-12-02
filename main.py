#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the microwave's one-line excuse to /output/entry.txt
(or $ENTRY_OUTPUT_DIR/entry.txt). Python 3 stdlib only, deterministic.
"""

import os

LINE = "I kept the plate spinning so you wouldn't notice the magnetron retired mid-shift and told no one."


def main() -> None:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
