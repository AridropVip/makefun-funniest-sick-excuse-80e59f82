"""One Line: The Funniest Excuse for Calling in Sick.

The excuse treats a dead houseplant like a crime scene: the caller
is the only suspect, so leaving home would look like tampering with
the evidence.
"""

import os
from pathlib import Path

LINE = (
    "I can't come in: my houseplant died and I'm the only suspect, "
    "so I have to stay home and not tamper with the crime scene."
)
LIMIT = 160


def validate(line: str) -> str:
    """Enforce the bounty gate: one line, 1..160 characters."""
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over the {LIMIT} limit")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
