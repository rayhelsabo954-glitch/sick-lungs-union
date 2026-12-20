#!/usr/bin/env python3
"""Write the sick-day excuse the bounty asks for.

The joke: the employee was willing, but the body held a vote
overnight. The lungs, being two, outvoted the one employee
who wanted to get up, so the bed wins by democratic process.
Addressing the boss first frames it as the actual phone call.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, boss—I tried to get up, but my body unionized "
    "overnight and voted 2-to-1 (both lungs) to stay in bed."
)

MAX_CHARS = 160


def check_excuse(text):
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit is {MAX_CHARS}")
    if not text.endswith("."):
        raise ValueError("excuse must end as one complete sentence")
    return len(text)


def main():
    chars = check_excuse(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    print(f"{chars} characters written to {target}")
    print(EXCUSE)


if __name__ == "__main__":
    main()
