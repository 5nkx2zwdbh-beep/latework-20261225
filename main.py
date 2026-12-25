#!/usr/bin/env python3
"""Make.fun contest entry: an original one-line excuse for being late to work.

Why this line works:
- It hijacks everyday corporate jargon ("sync") and drops it onto an
  instantly recognizable domestic trap: making eye contact with a chatty
  neighbor right as you are trying to leave for work.
- The closer ("could have been a nod") flips the classic workplace gripe
  ("that meeting could've been an email") into a fast, visual punchline.
- It sounds like something a real coworker would actually say deadpan
  while walking past desks with coffee in hand.
- It beats generic traffic, alarm, or transit excuses by turning an
  ordinary morning delay into workplace satire without a single cliché.
"""

import os
from pathlib import Path

MAX_CHARS = 140

# Revision: tightened wording by cutting "in the lobby" and "really", swapping
# "stuck in" for deadpan corporate "pulled into", moving location into
# "hallway sync", and contracting "could have" to "could've" for spoken punch.
LINE = (
    "Sorry I'm late—I made eye contact with my neighbor and got pulled into "
    "a 20-minute hallway sync that could've been a nod."
)


def check_line(line: str) -> None:
    """Validate that the contest entry meets length and content rules."""
    assert line and "\n" not in line, "Entry must be a single non-empty line."
    assert len(line) <= MAX_CHARS, f"Entry exceeds {MAX_CHARS} chars: {len(line)}"
    assert "sync" in line.lower(), "Entry must include the workplace keyword 'sync'."
    assert "traffic" not in line.lower(), "Entry must avoid generic traffic excuses."


def main() -> None:
    """Validate the entry and write it to entry.txt in the target directory."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
