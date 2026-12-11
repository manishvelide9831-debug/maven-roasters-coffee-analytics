# 02 — Cleaning (Day 2, Wed 9 Dec 2026)

**Dataset:** as doc 01. **Tools:** Excel for the web, using the Day 1
workbook with Revenue (L), Month (M) and Fixed Date (N) already in place.
Do not rebuild Month from column B — that produced the `4/13/4929` error
on Day 1.
**Done when:** the three checks below are run, the clean workbook is saved
as a new file, and the results are written down.

## Step 1 — Duplicates

1. Select column A (`transaction_id`), Data → Remove Duplicates.
2. **Expected: 0 duplicates.** All 149,116 transaction_ids are unique.
3. If any are reported, stop and investigate before deleting — a duplicate
   ID in a till export can be a re-rung sale, which is a judgement call,
   not a silent delete. (No practice duplicates were added to this dataset.)

## Step 2 — Missing values

1. In an empty cell: `=COUNTBLANK(A2:K149117)` — blanks across all
   11 columns. Excel for the web has no Go To Special → Blanks, so this
   formula is the way to count blanks there.
2. **Expected: 0 blank cells**, including `product_detail`.
3. If blanks appear, note which column before filling anything — a blank
   price and a blank product name are different problems.

## Step 3 — Value ranges

| Check | Expected |
|---|---|
| Rows | 149,116 |
| transaction_qty | 1–8, none zero or negative |
| unit_price | $0.80–$45.00 (the $45 end is coffee beans by the bag, not an error) |
| transaction_time | 06:00–20:59:32 |
| Stores | Hell's Kitchen 50,735 · Astoria 50,599 · Lower Manhattan 47,782 |
| Duplicate full rows | 0 |

A value outside these ranges earns a line in the README, not a silent fix.

## Step 4 — Save the clean file

Save As a new workbook (the repo's Day 2 file is
`Coffee Shop Sales -clean.xlsx`) and keep the original CSV untouched, so
the raw data is always recoverable. Later work is saved as new
progress-named files (e.g. `Coffee Shop Sales - Day 3.xlsx`) rather than
overwriting earlier snapshots.

## Decision recorded

"Clean enough" was defined before checking: unique IDs, no blanks,
sensible ranges. The dataset passed all three — a clean dataset is a
finding, not a failed task. A duplicate would have mattered because
double-counted sales inflate revenue.

## What went wrong

- **Go To Special → Blanks does not exist in Excel for the web.** The Go
  To window has no Special button. Final fix: `=COUNTBLANK(A2:K149117)`,
  result 0. The cleaning guide was corrected to use COUNTBLANK.
- **Check values left in column P.** The MIN/MAX/COUNTIF check values from
  this day stayed in the sheet beside the data. They affect auto-detected
  ranges (e.g. pivot sources) and must be removed in Power Query when the
  workbook is loaded into Power BI (doc 06, when written).
