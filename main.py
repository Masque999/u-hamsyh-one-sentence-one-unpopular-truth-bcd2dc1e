"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only; no network, no reads outside the repo.
"""

import os
from pathlib import Path

ENTRY = "Nobody is actually busy, they are just prioritising something that isn't you."


def main() -> None:
    # Gate: one sentence, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
