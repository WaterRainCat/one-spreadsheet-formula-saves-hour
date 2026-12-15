# One Spreadsheet Formula That Saves an Hour - idea notes

Candidates considered:

- Reverse lookup for the last matching value:
  `=LOOKUP(2,1/($A$2:$A$1000=$D2),$B$2:$B$1000)`. Powerful, but the
  `1/(range=...)` array trick is exactly the kind of thing whose
  behaviour differs between Excel versions and Google Sheets (array
  entry, ARRAYFORMULA). A judge checking "works exactly as written"
  could reasonably doubt it.
- `TEXTJOIN` + `IF` to collect all matches into one cell. Same array
  compatibility problem, plus TEXTJOIN is missing from older Excel.
- `SUMIFS` summary per category. Universally compatible, but it is the
  formula everyone already knows; the hour it saves is hard to make
  vivid in a tiny table.
- Cleaning imported text with `PROPER(TRIM(...))`. Compatible and
  useful, but a smaller chore than reconciling two lists.

Chosen: two-list reconciliation with `IF` + `COUNTIF`, flagging each
row of list A as `MISSING`, `DUPLICATE xN` or `ok` against list B.

Why: `IF`/`COUNTIF`/`&` work identically in every Excel version and in
Google Sheets, so correctness is beyond argument. The manual work it
replaces is concrete (sort both lists, scan hundreds of rows, still
miss the duplicate), the example table shows all three outcomes plus an
extra item in B, and the error checklist covers the real traps: the
range sliding without `$`, a range too short for the data, trailing
spaces and text-vs-number IDs from imports, leading-zero false matches,
blank rows and duplicates inside list A itself.

Example verified cell by cell: B holds INV-102, INV-101, INV-101,
INV-105, so INV-101 counts 2 (DUPLICATE x2), INV-102 counts 1 (ok),
INV-103 and INV-104 count 0 (MISSING). Entry length: 984 characters
including the trailing newline, inside the 1000 cap.
