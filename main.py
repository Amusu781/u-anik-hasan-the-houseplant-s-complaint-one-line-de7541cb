#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a
week without water to /output/entry.txt.
"""

import os

LINE = "Day seven. You watered the succulent twice. My resignation letter is in the soil."


def main() -> None:
    # Gate self-check: 1-140 chars, at most 20 words, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line out of gate length"
    assert LINE.strip(), "line is only whitespace"
    assert len(LINE.split()) <= 20, "line over 20 words"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the output directory's CONTENTS, never the directory itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
