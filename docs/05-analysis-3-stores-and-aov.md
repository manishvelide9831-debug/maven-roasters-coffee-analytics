# 05 — Analysis 3: stores and average order value (Day 3, Thu 10 Dec 2026)

**Dataset/tools:** as docs 01–02.
**Done when:** two charts with takeaways, plus the findings written in
plain English. The Day 3 workbook (`Coffee Shop Sales - Day 3.xlsx`) and
README were uploaded to GitHub the same evening, leaving the Day 2 file
untouched so file names show progression.

## Chart 1 — Store comparison

Pivot: store_location → Rows, Revenue → Values (Sum), transaction_id →
Values (Count). Pie chart of revenue by store, with a Working column
beside the pivot showing each exact share as a written calculation
(e.g. `232,243.91 / 698,812.33 = 33.2%`).

| Store | Revenue | Share | Transactions | AOV | Items per visit |
|---|---:|---:|---:|---:|---:|
| Hell's Kitchen | $236,511.17 | 33.8% | 50,735 | $4.66 | 1.41 |
| Astoria | $232,243.91 | 33.2% | 50,599 | $4.59 | 1.40 |
| Lower Manhattan | $230,057.25 | 32.9% | 47,782 | $4.81 | 1.50 |
| **Total** | **$698,812.33** | 100% | **149,116** | **$4.69** | 1.44 |

Lower Manhattan's AOV is highest because customers buy more items per
visit (1.50 vs 1.40–1.41), not because prices are higher — its average
unit price is actually the lowest ($3.21 vs $3.27 Astoria, $3.30 Hell's
Kitchen), and it leads on AOV in every month ($4.80–$4.85).

**Takeaway:** "The three stores make almost the same revenue, but Lower
Manhattan does it with the fewest visits — its average order is highest
at $4.81 because customers buy more items per visit."

## Chart 2 — Average order value by month

AOV = revenue ÷ transactions. There is no AOV button in a pivot, so build
a small table (A Month, B AOV, C Revenue, D Transactions) with
B2 `=ROUND(C2/D2,2)` down to B7, Month formatted `mmm yyyy`, then a
clustered column chart of A1:B7 with axis minimum 0 and title
"Average order value by month".

| Month | AOV | Revenue | Transactions |
|---|---:|---:|---:|
| Jan 2023 | $4.72 | $81,677.74 | 17,314 |
| Feb 2023 | $4.65 | $76,145.19 | 16,359 |
| Mar 2023 | $4.66 | $98,834.68 | 21,229 |
| Apr 2023 | $4.69 | $118,941.08 | 25,335 |
| May 2023 | $4.67 | $156,727.76 | 33,527 |
| Jun 2023 | $4.71 | $166,485.88 | 35,352 |

**Takeaway:** "Average order value barely moved all six months
($4.65–$4.72) while revenue doubled — the growth came from more visits,
not bigger baskets." Items per visit stayed at 1.44 every month.

## What went wrong

- **Pie percentages rounded to 33/33/34** and Excel for the web has no
  percentage-decimal option in the data-label panel. Final fix: untick
  Percentage, leave Value, and show exact shares (33.8/33.2/32.9%) in a
  Working column with the calculation written out.
- **AOV Month column showed 44927** (Excel's serial for 1 Jan 2023).
  Formatted as `mmm yyyy`.
- **Copying the AOV formula column gave `#REF!`** — relative references
  shifted off the sheet. Final fix: Paste Values, since only the answers
  were needed in the chart table.
- **AOV chart title/axis:** title was just "AOV" and the axis ran
  4.60–4.74, exaggerating a tiny range. Title set to "Average order value
  by month", axis minimum 0.
- **Work built in the wrong file:** Day 3 charts were built in the
  original "Coffee Shop Sales" working file, not the clean file. Lesson:
  keep opening the same working file; the GitHub Day 3 file is the working
  file, renamed.
- **README typos** ("28 days per day", a missing dash) — fixed and
  verified in the repo.
