"""Small Refactor, 214 Files, One Line.

Writes a single deadpan commit message to /output/entry.txt
(or to the path in ENTRY_OUTPUT when set).
Pure standard library, deterministic: the same line every run.
"""

import os
from pathlib import Path

LINE = "small refactor: renamed one variable; 214 files are in therapy now"


def main() -> None:
    # The gate allows 1 to 140 characters of UTF-8 text; fail loudly
    # rather than submitting a line the scorer would refuse.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-140")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    output = Path(
        os.environ.get("ENTRY_OUTPUT")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output/entry.txt"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    # Read it back: the grader gates on UTF-8 text of 1-140 chars,
    # so verify the file we just wrote is exactly that.
    written = output.read_text(encoding="utf-8").strip()
    if written != LINE:
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
