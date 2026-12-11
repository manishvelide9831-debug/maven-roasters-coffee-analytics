# 03 — Analysis 1: monthly trend and weekday (Day 3, Thu 10 Dec 2026)

**Dataset/tools:** as docs 01–02; Day 2 clean workbook.
**Done when:** two charts, each with a one-line takeaway written in a cell
below the chart (Excel for the web cannot put a caption inside a chart).

## Chart 1 — Monthly revenue trend

Build from a small typed Month/Revenue table taken from the Day 1 pivot
(not a PivotChart — see doc 01), clustered column chart, values to
2 decimal places. Expected values are the doc 01 answer key
(Jan $81,677.74 … Jun $166,485.88, total $698,812.33).

The monthly totals alone mislead: February looks like a dip only because
it has 28 days. Revenue per day is the fair comparison:

| Month | Total revenue | Days | Revenue per day |
|---|---:|---:|---:|
| Jan 2023 | $81,677.74 | 31 | $2,634.77 |
| Feb 2023 | $76,145.19 | 28 | $2,719.47 |
| Mar 2023 | $98,834.68 | 31 | $3,188.22 |
| Apr 2023 | $118,941.08 | 30 | $3,964.70 |
| May 2023 | $156,727.76 | 31 | $5,055.73 |
| Jun 2023 | $166,485.88 | 30 | $5,549.53 |

**Takeaway:** "Revenue rose from $81,678 in January to $166,486 in June,
rising every month from February onwards. February's lower total is only
because it has 28 days. Per day, February ($2,719) beat January ($2,635)."

## Chart 2 — Revenue by weekday

1. Weekday column O: O1 `Weekday`, O2 `=TEXT(N2,"dddd")` (N is Fixed Date),
   filled down with Go To O149117 → Ctrl+Shift+Up → Ctrl+D.
2. Pivot: Weekday → Rows, Revenue → Values (Sum), transaction_id → Values
   (Count). Order Monday → Sunday. Chart from the pivot values with the
   vertical-axis minimum set to 0.

| Weekday | Revenue | Transactions |
|---|---:|---:|
| Monday | $101,677.28 | 21,643 |
| Tuesday | $99,455.94 | 21,202 |
| Wednesday | $100,313.54 | 21,310 |
| Thursday | $100,767.78 | 21,654 |
| Friday | $101,373.00 | 21,701 |
| Saturday | $96,894.48 | 20,510 |
| Sunday | $98,330.31 | 21,096 |

Saturday's total is lowest only because the window contains 25 Saturdays
against 26 of every other weekday — the same calendar trap as February.
Per day, the spread is only about 3%.

**Takeaway:** "No weekday is busier than any other — demand is steady all
week, so staffing and stock can stay level."

## Decision recorded

A monthly total is not a fair comparison when months have different
lengths, so the February story was checked per day and corrected instead
of repeated. Numbers were derived by pivot first, then calculated, then
charted — not typed in from a script.

## What went wrong

- **Weekday column would not fill down** by double-clicking the fill
  handle (one step at a time). Final fix: Go To O149117, Ctrl+Shift+Up,
  Ctrl+D.
- **Name Box / Go To reject colon ranges** (`O2:O149117` → "The syntax of
  this name is incorrect"); they take single cells only. Copy can also
  expire while navigating with Go To — prefer Fill Down for big columns.
  The letter O and number 0 look identical in the font (`0149117` is not
  a cell).
- **Takeaway contradicted itself** ("climbed every month" while February
  is below January). Rewritten as above, in workbook and README.
- **Weekday chart axis started at 94,000**, exaggerating tiny differences.
  Set to 0. Monthly values showed 1 decimal and Friday none — formatted
  to 2. "Wednesday" wrapped as "Wednesd ay" — chart widened. The takeaway
  was once typed into the chart's Series Name box — Escape, then type it
  in a cell below the chart.
