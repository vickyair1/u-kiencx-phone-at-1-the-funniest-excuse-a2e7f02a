# SPDX-License-Identifier: MIT
"""Write the dying phone's excuse at 1% battery."""

from pathlib import Path

LINE = "You snoozed me nine times this morning. At 1%, I'm snoozing you back — permanently."


def main() -> None:
    if not LINE.strip() or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be 1-140 non-blank characters")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
