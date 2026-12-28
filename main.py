"""Write the one-line excuse entry to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "It's my childhood dog plus a year, but depending on what he'd chewed, "
    "he was Biscuit, Biscuits or HEY!; all three just got rejected."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry fails the gate"
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
