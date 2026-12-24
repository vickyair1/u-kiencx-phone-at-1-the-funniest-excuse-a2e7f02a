# SPDX-License-Identifier: MIT
"""Write the dying phone's excuse at 1% battery."""

from pathlib import Path

LINE = "You snoozed me nine times this morning. At 1%, I'm snoozing you back — permanently."


def validate(line: str) -> None:
    """Enforce the competition gate: 1-140 non-blank UTF-8 characters."""
    if not line.strip() or not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 non-blank characters")
    line.encode("utf-8")  # raises if the text cannot be encoded


def main() -> None:
    validate(LINE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
