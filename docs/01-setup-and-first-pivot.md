# 01 — Setup and first pivot (Day 1, Tue 8 Dec 2026)

**Dataset:** Maven Roasters coffee shop sales (Maven Analytics, public
domain; fictional business), `Coffee Shop Sales.csv` — 149,116 rows,
11 columns, 1 Jan – 30 Jun 2023, three New York stores (Hell's Kitchen,
Astoria, Lower Manhattan), 80 products. Dates are day-first (DD-MM-YYYY).
**Tools:** Windows laptop, Excel for the web (no Microsoft 365 subscription),
Power BI Desktop, Git, GitHub.
**Done when:** tools installed, CSV open in Excel, and a pivot of revenue by
month matching the answer key below.

## Setup steps

1. Install Power BI Desktop (Microsoft Store). No sign-in is needed to build
   a local report.
2. Install Git.
3. Create a GitHub account and a public repo for the project
   (`maven-roasters-coffee-analytics`), with a README that describes only
   work actually done so far.
4. Download the CSV and open it in Excel for the web. Keep the original CSV
   untouched; all work happens in workbook copies.
5. Explore: Ctrl+End lands on row 149,117 (header + 149,116 sales).
   Columns: A transaction_id, B transaction_date, C transaction_time,
   D transaction_qty, E store_id, F store_location, G product_id,
   H unit_price, I product_category, J product_type, K product_detail.

## Step 1 — Revenue column (L)

- L1: `Revenue`. L2: `=D2*H2` (quantity × unit price), filled down to
  row 149,117. Spot-check row 2: 2 × $3.00 = $6.00.
- To fill a big column in Excel for the web: Go To the bottom cell, select
  upward with Ctrl+Shift+Up, then Ctrl+D (Fill Down). The fill handle and
  copy/paste are unreliable here (see "What went wrong").

## Step 2 — Fixed Date (N) and Month (M) columns

Excel for the web reads the day-first CSV dates month-first (US style):
12-05-2023 (12 May) becomes 5 Dec 2023, while 13-05-2023 stays as text.
So the workbook carries both kinds of cell in column B, and one formula
handles both:

- N1: `Fixed Date`.
  N2: `=IF(ISNUMBER(B2),DATE(YEAR(B2),DAY(B2),MONTH(B2)),DATE(RIGHT(B2,4),MID(B2,4,2),LEFT(B2,2)))`
  filled down. The DAY/MONTH swap in the first branch is deliberate — it
  un-does Excel's month-first misreading. Do not "fix" it to
  DATE(YEAR,MONTH,DAY); that breaks every date.
- M1: `Month`. M2: `=DATE(YEAR(N2),MONTH(N2),1)`, filled down, formatted
  `mmm yyyy`.

## Step 3 — First pivot: revenue by month

1. Click inside the data, Insert → PivotTable, new worksheet.
2. Month → Rows; Revenue → Values (must say **Sum of Revenue**);
   transaction_id → Values (**Count of transaction_id**).
3. Sort Month rows Jan → Jun.

## Expected results (answer key)

| Month | Revenue | Transactions |
|---|---:|---:|
| Jan 2023 | $81,677.74 | 17,314 |
| Feb 2023 | $76,145.19 | 16,359 |
| Mar 2023 | $98,834.68 | 21,229 |
| Apr 2023 | $118,941.08 | 25,335 |
| May 2023 | $156,727.76 | 33,527 |
| Jun 2023 | $166,485.88 | 35,352 |
| **Total** | **$698,812.33** | **149,116** |

If the pivot matches, the dates and Revenue column are right. If not: check
the formulas filled all the way down, that no filter is on, and that
Revenue is quantity × price, not either alone.

## Decision recorded

Revenue by month is the first question because a roaster needs to know
whether growth is real or one good month — and February's lower total
needed explaining rather than just reporting (see doc 03).

## What went wrong

- **Month formula failed twice.** First `=DATE(RIGHT(B2,4),MID(B2,4,2),LEFT(B2,2))`
  produced `4/13/4929` — Excel had stored some dates as serial numbers, so
  the text functions read digits from the serial. Then
  `=DATE(YEAR(B2),MONTH(B2),1)` produced "Dec 2023" and `#VALUE!` because
  of the month-first parsing above. Final fix: the Fixed Date column in
  Step 2. A later browser check flagged its DAY/MONTH swap as an error;
  it is not — we left it and recorded why.
- **Chart from the pivot came out empty, then showed an extra series.**
  A PivotChart's Count series cannot be deleted in Excel for the web
  (Delete does nothing, no PivotTable Fields panel). Final fix: build
  charts from a small typed table instead of from the pivot.
- **Row count wrong at first:** 144,676 was quoted; the real count is
  149,116. **Latest time wrong at first:** 20:57 was the last row's time;
  the true maximum is 20:59:32.
- **OneDrive was 100% full** (5 GB of 5 GB). Fixed by deleting files and
  emptying the recycle bin.
