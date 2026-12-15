# one-spreadsheet-formula-saves-hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/WaterRainCat/one-spreadsheet-formula-saves-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/WaterRainCat/one-spreadsheet-formula-saves-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

An entry for the make.fun **One Spreadsheet Formula That Saves an Hour**:
one reusable Excel / Google Sheets formula with a tiny example table, a
when-to-use line and an error checklist, in at most 1000 characters.

The formula reconciles two lists in one drag: paste it beside list A and
every row is flagged `MISSING`, `DUPLICATE xN` or `ok` against list B -
no sorting either list, no eyeballing hundreds of rows.

```
=IF($A2="","",IF(COUNTIF($B$2:$B$1000,$A2)=0,"MISSING",IF(COUNTIF($B$2:$B$1000,$A2)>1,"DUPLICATE x"&COUNTIF($B$2:$B$1000,$A2),"ok")))
```

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and
the resulting file has mode 0644. See `IDEA.md` for the candidates
considered and why this one was chosen.

## Why this formula

`IF` and `COUNTIF` exist in every Excel version and in Google Sheets, so
the formula pastes cleanly anywhere with no array-entry or dynamic-array
requirements. Reconciling two lists (invoices against payments, a roster
against sign-ins) is the classic hour of manual work: sorting both sides
and scanning for gaps. One drag replaces it, and filtering the result
column leaves only the exceptions worth chasing. The duplicate count is
the part people forget to check by hand - a payment recorded twice looks
exactly like a payment recorded once until this flags it.
