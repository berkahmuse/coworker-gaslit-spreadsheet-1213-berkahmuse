"""AI Coworker One-Liner Sprint entry (@berkahmuse).

The joke: a confidently wrong AI coworker does not merely get the
spreadsheet wrong -- it gaslights the spreadsheet itself, with such
conviction that the (correct) numbers end up apologizing for being
right. The punchline lands on the final three words, where the victim
of the gaslighting is revealed to have been right all along.

Writes the single line to /output/entry.txt, validating that it is
1-120 characters and exactly one line before writing.
"""

import os

LINE = (
    "My AI coworker gaslit our spreadsheet so well, "
    "the numbers apologized for being right."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
