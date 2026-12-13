# maven-roasters-coffee-analytics
Coffee shop sales analysis for Maven Roasters, Jan to Jun 2023. Excel and Power BI portfolio project.
Status: Work in progress, Phase 1 of 3, finishing 31 December 2026. Updated as I go.
About this project
For this project I used the Maven Roasters coffee shop sales dataset, which covers 1 January to 30 June 2023 and has 149,116 transactions across 11 columns. I set up Power BI Desktop, Git and GitHub, then explored the data in Excel. I added a Revenue column (quantity × unit price) and a Month column, after finding and fixing a date problem where Excel had read the dates month-first. Then I built my first pivot table showing revenue by month: January $81,677.74, February $76,145.19, March $98,834.68, April $118,941.08, May $156,727.76 and June $166,485.88, for a total of $698,812.33. Next I cleaned the data and checked it: 0 duplicate transaction IDs, 0 blank cells, and all ranges matched. Then I analysed it in three parts: the monthly revenue trend and revenue by weekday, the peak hour by store with the best and worst products and the category mix, and the store comparison with average order value by month. The current workbook is Coffee Shop Sales - Day 3.xlsx.


Day 2 — Cleaning (9 Dec 2026): checked 149,116 transaction_ids — 0 duplicates; checked all 11 columns — 0 blank cells; checked ranges — quantity 1–8, unit price $0.80–$45.00, times 06:00–20:59. Dates were day-first (DD-MM-YYYY) and had been read month-first by Excel, so I repaired them in a Fixed Date column before rebuilding Month. Saved the clean workbook as a new file and kept the original CSV untouched.


Day 3 — Analysis 1 (10 Dec 2026): built two charts, monthly revenue trend and revenue by weekday. Revenue rose from $81,678 in January to $166,486 in June, rising every month from February onwards. February's lower total is only because it has 28 days. Per day, February ($2,719) beat January ($2,635). Weekday revenue is steady all week ($96,894–$101,677), so no weekday is busier than any other. Added a Weekday column from the Fixed Date and built a second pivot table to get the weekday numbers.


Day 3 — Analysis 2 (10 Dec 2026): built four charts - peak hour by store, all 80 products largest to smallest, top 10 and bottom 10 products, and revenue by category. Added an Hour column and built a pivot with hour and store: 10:00 is the peak hour at every store, and the 08:00–10:00 rush makes 37% of all revenue ($256,543); Astoria opens later and closes earlier, with no sales before 07:00 or after 19:59. The top 10 products make $177,375 (25% of revenue) while the bottom 10 make $13,309 (under 2%). Coffee and tea together make two-thirds of all revenue (66.7%).


Day 3 — Analysis 3 (10 Dec 2026): compared the three stores and tracked average order value by month. The stores make almost the same revenue, but Lower Manhattan does it with the fewest visits — its average order is highest at $4.81 because customers buy more items per visit (1.50 vs 1.40), not because prices are higher. Average order value barely moved all six months ($4.65–$4.72) while revenue doubled, so the growth came from more visits, not bigger baskets.

## How to replicate

Step-by-step docs for every part, including what went wrong and how it was fixed: [docs/](docs/README.md)

Day 4 — Power BI Dashboard 1 and forecasting (11 Dec 2026): built the first Power BI dashboard from the Day 3 workbook — KPI cards (revenue $698,812.33, transactions 149,116, average order value $4.69), monthly and weekday revenue charts, and a daily revenue line with a July forecast. Then I backtested forecasting in Excel: pretending June had not happened, I predicted it from January to May three ways. May average predicted $151,672 (error -8.90%), a linear trend predicted $159,526 (error -4.18%), and trend plus weekday adjustment predicted $159,469 (error -4.21%, daily MAPE 8.08%) against June actual $166,486. Weekday adjustment adds almost nothing because demand is steady all week. All methods under-predicted as growth accelerated, so the July forecast of about $188,243 is presented as roughly $188k ±5%, not a single exact number.

![Power BI Dashboard 1 showing revenue by month, store and weekday](images/Screenshot%202026-12-12%20215848.png)

Day 5, 12 Dec 2026. I built the June 2023 forecast vs actual chart on a new sheet named Forecast chart, linking June rows from the Forecast sheet. All three methods under predicted June by 4 to 9 percent because growth accelerated beyond the January to May trend. I also built Dashboard 2 in Power BI with revenue by hour and store and revenue by product category. Peak hour is 10am at every store and coffee plus tea make 66.7 percent of revenue.

![Power BI Dashboard 2 showing revenue by hour and store and revenue by product category](images/Screenshot%202026-12-12%20215921.png)

![June 2023 forecast vs actual line chart](images/Screenshot%202026-12-12%20215658.png)

## Day 6, Python pipeline, DuckDB and star schema, 13 Dec 2026

Phase 2 started. I designed the main data with duplicates and blanks to make it realistic, like real till data. Solid data contains 149361 rows, 137 duplicate transaction_id rows and 108 blank cells. My Python cleaning found and removed them, returning to 149116 clean rows and revenue 698812.33, matching Phase 1 exactly.

I loaded the clean data into DuckDB, built a Kimball star schema with fact_sales, dim_store, dim_product and dim_date, split the data into a backfill file and five daily packets for 26 to 30 Jun 2023, then ran an incremental production pipeline. Bad rows go to quarantine, every run writes logs/pipeline.log, loaded files move to done, and rerunning the same packet loads 0 new rows. Final pipeline total 149116 rows, revenue 698812.33.

Scripts: explore.py, load_to_duckdb.py, create_star_schema.py, split_daily_files.py, load_sales.py

Step by step replication: docs/day6-python-pipeline.md

Full code explanation and logic: code-logs/code-log-day6.md

![Day 6 cleaning output](images/day6-cleaning-output.png)

![Day 6 DuckDB load](images/day6-duckdb-load.png)

![Day 6 star schema](images/day6-star-schema.png)

![Day 6 pipeline complete](images/day6-pipeline-complete(1).png)

![Day 6 idempotency and logs](images/day6-idempotency-and-logs.png)
