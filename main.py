"""A Dog's One-Line Yelp Review: one short, funny Yelp review by a dog.

Writes the review to <output_dir>/entry.txt. Standard library only,
no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "1 star: the mailman brought me nothing again, just bills and a coupon "
    "for the vacuum, so I barked at the door for twenty minutes. Will "
    "return tomorrow to do it all again. Would not recommend."
)


def main() -> None:
    # The sealed gate accepts 1-240 characters of non-whitespace text.
    stripped = LINE.strip()
    if not stripped or len(stripped) > 240 or "\n" in stripped:
        raise ValueError("line must be one line of 1-240 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
