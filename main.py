"""The Funniest One-Line Late Excuse — entry program.

Writes one single-sentence excuse for being late to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, I got stuck behind a dad teaching his toddler "
    "the revolving door, and the lesson had sequels."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert LINE.strip(), "entry must not be only white space"
    # Single sentence: exactly one sentence-ending punctuation mark, at the end.
    assert LINE.endswith(".") and sum(LINE.count(c) for c in ".!?") == 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
