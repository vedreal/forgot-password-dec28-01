"""Write the one-line excuse entry to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "It's my childhood dog plus a year, but depending on what he'd chewed, "
    "he was Biscuit, Biscuits or HEY!; all three just got rejected."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 140 characters, one line,
    # not only whitespace (the harness gate for this bounty).
    assert 1 <= len(LINE) <= 140, "entry fails the length gate"
    assert LINE.strip() and "\n" not in LINE, "entry fails the one-line gate"
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
