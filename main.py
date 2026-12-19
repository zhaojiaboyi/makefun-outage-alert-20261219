#!/usr/bin/env python3
"""Three-word production outage alert entry.

Writes one alert (at most 140 characters) to entry.txt in the output
directory the grader provides. Standard library only, no network,
byte-identical on every run.
"""

import os
import sys

# Three-word alert, then the parenthetical nobody wanted to write.
LINE = (
    "Production is down (someone typed 'just restart it' in the "
    "incident channel, and the database took it personally)."
)

MAX_CHARS = 140


def output_path() -> str:
    """Where the grader expects entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def check_line(line: str) -> str:
    """Return the line if it passes the gate, else a safe fallback."""
    cleaned = " ".join(line.split())
    if 1 <= len(cleaned) <= MAX_CHARS and cleaned.strip():
        return cleaned
    return "Production is down (reasons pending, courage required)."


def main() -> int:
    line = check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            with open(path, "wb") as retry:
                retry.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
