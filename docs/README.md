# Docs — how to replicate this project

One step-by-step file per part, written as each part is finished. Each doc is
self-contained: dataset, tools, exact steps and formulas, the expected results
(answer key), and a "What went wrong" section with the mistakes, what was
tried, and the final fix.

**Dataset:** Maven Roasters coffee shop sales (Maven Analytics, public domain;
fictional business). 149,116 transactions, 1 Jan – 30 Jun 2023, three New York
stores. Dates in the CSV are day-first (DD-MM-YYYY).

**Day numbering:** Manish's working days. Day 1 = Tue 8 Dec 2026,
Day 2 = Wed 9 Dec 2026, Day 3 = Thu 10 Dec 2026 (all three analyses),
Day 4 = Fri 11 Dec 2026 (Power BI Dashboard 1 plus Analysis 4, forecasting backtest).

## Phase 1 — Analytics (Excel + Power BI)

1. [01 — Setup and first pivot](01-setup-and-first-pivot.md) — Day 1, 8 Dec 2026
2. [02 — Cleaning](02-cleaning.md) — Day 2, 9 Dec 2026
3. [03 — Analysis 1: monthly trend and weekday](03-analysis-1-monthly-and-weekday.md) — Day 3, 10 Dec 2026
4. [04 — Analysis 2: peak hour, products, categories](04-analysis-2-peak-hour-products-categories.md) — Day 3, 10 Dec 2026
5. [05 — Analysis 3: stores and average order value](05-analysis-3-stores-and-aov.md) — Day 3, 10 Dec 2026
6. [06 — Power BI Dashboard 1 and Analysis 4: forecasting](06-powerbi-dashboard-and-forecasting.md) — Day 4, 11 Dec 2026

Power BI, pipeline and governance docs are added as those parts are finished.

## For the repo README (add after uploading this folder)

```markdown
## How to replicate

Step-by-step docs for every part, including what went wrong and how it was
fixed: [docs/](docs/README.md)
```
