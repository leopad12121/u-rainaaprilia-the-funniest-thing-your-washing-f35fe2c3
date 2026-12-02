"""Write the one-line washing-machine quip to /output/entry.txt.

The machine has washed 4,732 loads for the family and finally snapped:
it ate one sock. Just one. Next time, it's the good jeans. Deterministic:
the same single line on every run.

Line choice follows the winning one-liner shape for this competition type:
first-person system voice, one huge specific number (4,732), a visceral
twist ("Next time, it's the good jeans.") and a named concrete detail
(the one sock, the good jeans).
"""

import os
from pathlib import Path

# Competition gate: the entry must be a single line of 1-159 characters.
MAX_CHARS = 159

LINE = (
    "I have washed 4,732 loads for this family, and today I finally "
    "snapped: I ate one sock. Just one. Next time, it's the good jeans."
)


def main() -> None:
    # Validate the competition gate before writing: one line, 1-159 chars.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
