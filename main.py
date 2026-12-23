"""Elevator excuse one-liner for make.fun.

Writes exactly one first-person line (<=160 chars) to entry.txt
in MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

# The grudge: a specific passenger, a specific button, a counted habit.
# Setup first, punchline held for the back half of the line.
_SETUP = "I stopped between 7 and 8 because the man on 7 hits Close Door 14 times every ride"
_PUNCHLINE = "so I finally closed something he couldn't reopen"


def build_line() -> str:
    line = f"{_SETUP}, {_PUNCHLINE}."
    assert "\n" not in line
    assert 1 <= len(line) <= 160, len(line)
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
