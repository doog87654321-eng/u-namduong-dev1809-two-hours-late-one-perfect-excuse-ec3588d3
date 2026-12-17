"""Writes the excuse texted to the boss after waking up two hours late.

The entry must be a single line of plain text. Before writing, the
line is normalized (all whitespace runs collapsed to one space, ends
trimmed) and self-checked against the length limits, so a future
edit that breaks the one-line format fails loudly here instead of
silently producing an invalid entry.
"""

import os

LINE = (
    "Sorry boss — my alarm went off, I negotiated a two-hour extension "
    "with it, and it turns out snooze buttons don't honor contracts."
)

MAX_CHARS = 200
MAX_WORDS = 40
OUTPUT_PATH = "/output/entry.txt"


def normalize(text: str) -> str:
    """Collapse every whitespace run to a single space and trim ends."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Return the normalized entry, or raise if it breaks the format."""
    entry = normalize(text)
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(entry.split())} words, limit is {MAX_WORDS}")
    return entry


def main() -> None:
    entry = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
