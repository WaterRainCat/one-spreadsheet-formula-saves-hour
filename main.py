#!/usr/bin/env python3
"""Write the spreadsheet-formula entry to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Standard library only.
"""

import os
import tempfile

# The entry: one reusable formula, a tiny example table, a when-to-use
# line and an error checklist. Gate cap is 1000 characters.
ENTRY = """Reconcile two lists in one drag (Excel + Sheets)

Formula - paste in C2, drag down beside list A:
=IF($A2="","",IF(COUNTIF($B$2:$B$1000,$A2)=0,"MISSING",IF(COUNTIF($B$2:$B$1000,$A2)>1,"DUPLICATE x"&COUNTIF($B$2:$B$1000,$A2),"ok")))

Example (A = invoices, B = payments, C = result):
A        B        C
INV-101  INV-102  DUPLICATE x2
INV-102  INV-101  ok
INV-103  INV-101  MISSING
INV-104  INV-105  MISSING

When to use: matching 500 invoices to payments, or a roster to sign-ins - no sorting or eyeballing; filter C and chase only MISSING/DUPLICATE. Swap A/B to catch extras in B (INV-105).

Error checklist:
- Keep $ on $B$2:$B$1000 or the range slides when dragged; extend 1000 past your last row or the tail reads MISSING.
- Clean imports: trailing spaces / text-vs-number IDs cause false MISSING - TRIM, format both columns alike. Leading zeros (00123 vs 123) can false-match.
- Blank A rows stay blank by design; duplicates inside A repeat the flag - dedupe A if counts matter."""

MAX_CHARS = 1000


def validate(text: str) -> None:
    """Gate mirror: non-blank UTF-8 text within the character cap."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")


def main() -> None:
    validate(ENTRY)
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
