"""Writes the excuse texted to the boss after waking up two hours late."""

import os

LINE = (
    "Sorry boss — my alarm went off, I negotiated a two-hour extension "
    "with it, and it turns out snooze buttons don't honor contracts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
