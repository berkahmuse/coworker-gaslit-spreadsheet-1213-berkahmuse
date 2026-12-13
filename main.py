"""AI Coworker One-Liner Sprint entry (@berkahmuse).

The joke: a confidently wrong AI coworker does not merely get the
spreadsheet wrong -- it gaslights the spreadsheet itself, with such
conviction that the (correct) numbers end up apologizing for being
right. The punchline lands on the final three words, where the victim
of the gaslighting is revealed to have been right all along.

Writes the single line to /output/entry.txt (no trailing newline, so
the file is exactly the 86-character line), validating the gate rules
before writing.
"""

import os

LINE = (
    "My AI coworker gaslit our spreadsheet so well, "
    "the numbers apologized for being right."
)


def validate(line: str) -> None:
    """Gate: UTF-8, 1-120 characters, exactly one clean line."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip() or line != " ".join(line.split()):
        raise ValueError("line must be non-blank and single-spaced")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
