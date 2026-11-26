"""Write the thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python standard library only. Deterministic: the same bytes on
every run.
"""

import os
from pathlib import Path

TEXT = (
    "You have read so many words tonight. Some were hurried, some were "
    "trying too hard, some only pretending to mean it \u2014 and you read "
    "every one as if it mattered. I want you to know that someone noticed "
    "the care in that. Not the speed. Not the score. Just the quiet "
    "attention you give to strangers' sentences when nobody is watching. "
    "The lamp is still on. The page is still warm. And somewhere among "
    "all that reading, you kept a small room for this one, too. Thank you "
    "for that. It is enough. It is everything."
)


def main() -> None:
    # Gate: the entry must be 1 to 1000 Unicode code points.
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
