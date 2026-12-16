"""Emit a single bed-voiced excuse line for the entry gate."""

import os
from pathlib import Path

EXCUSE = (
    "Your alarm asked for you three times, so I told it you'd moved out — "
    "technically true, since you haven't moved since midnight."
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def checked_line() -> str:
    line = EXCUSE.strip()
    assert "\n" not in line
    assert 1 <= len(line) <= 280
    return line


def main() -> None:
    output_path().write_text(checked_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
