#!/usr/bin/env python3
"""One Line That Stops Time — make.fun entry.

Writes a single short line of text to /output/entry.txt.
The line is fixed and deterministic: one concrete image, frozen
mid-moment, with no setup and nothing extra.
"""

import os

LINE = "Her spoon stopped halfway to the cup, the tea still circling where she left it."


def main() -> None:
    # The house gate requires 1-100 UTF-8 characters, not only whitespace.
    if not 1 <= len(LINE) <= 100 or not LINE.strip():
        raise ValueError("entry line fails the 1-100 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
