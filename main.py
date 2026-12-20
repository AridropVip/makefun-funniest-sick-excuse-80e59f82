"""Write one sick-day excuse for the one-line competition.

A good calling-in-sick excuse should sound briefly plausible and
then collapse into absurdity. Here the body becomes a workplace of
its own: the immune system organizes, walks out, and leaves the
employee negotiating from the bathroom floor. That final image is
the punchline, so the program protects the single line as written.
"""

import os
from pathlib import Path


# The excuse itself: one sentence, one escalating workplace metaphor.
EXCUSE = (
    "I can't come in: my immune system unionized overnight, voted to "
    "strike, and management (me) is negotiating from the bathroom floor."
)
LIMIT = 160


def validate(text):
    """Check the format rules before anything reaches the output."""
    if not isinstance(text, str):
        raise TypeError("excuse must be a string")
    if text.strip() != text:
        raise ValueError("excuse must not be padded with space")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("excuse must be a single clean line")
    if len(text) < 1:
        raise ValueError("excuse must not be empty")
    if len(text) > LIMIT:
        raise ValueError(f"excuse exceeds {LIMIT} characters")
    text.encode("utf-8")
    return text


def destination():
    """Honor the output folder the grading harness announces."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base).expanduser() / "entry.txt"


def main():
    excuse = validate(EXCUSE)
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(excuse + "\n", encoding="utf-8")
    print(f"entry written: {len(excuse)} characters")


if __name__ == "__main__":
    main()
