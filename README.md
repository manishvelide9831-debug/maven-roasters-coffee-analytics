# Maven Roasters Coffee Analytics

[![CI](https://github.com/manishvelide9831-debug/maven-roasters-coffee-analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/manishvelide9831-debug/maven-roasters-coffee-analytics/actions/workflows/ci.yml)

Coffee shop sales analysis and data pipeline for Maven Roasters, Jan to Jun 2023. Excel, Power BI, Python and DuckDB portfolio project.

Status: Work in progress, Phase 2 of 3, finishing 31 December 2026. Updated as I go.

## About this project

I built this project to show the full journey from raw coffee shop sales data to business decisions, then to a production style data pipeline. The dataset is fictional Maven Roasters sales from January to June 2023, three New York stores, 149116 transactions, 80 products and revenue 698812.33. I state the scale honestly. The data is small, so every technique here is justified by the failure it prevents, not by volume.

Phase 1 is analytics in Excel and Power BI, Days 1 to 5. I cleaned and checked the data, found the day first date trap, built PivotTable analysis for month, weekday, peak hour, products, categories and stores, built two Power BI dashboards, and backtested forecasting methods for June 2023. Key findings: revenue grew from 81677.74 in January to 166485.88 in June, growth came from more visits not bigger baskets, peak hour is 10am at every store, coffee plus tea make 66.7 percent of revenue, Hell's Kitchen leads revenue, Lower Manhattan has fewest visits but highest average order value at 4.81.

Phase 2 is data engineering in Python and DuckDB, started Day 6. I designed the main data with duplicates and blanks to make it realistic, like real till data, 149361 rows with 137 duplicate transaction_id rows and 108 blank cells. My pipeline cleans, quarantines bad rows, loads DuckDB, builds a Kimball star schema with fact_sales, dim_store, dim_product and dim_date, loads a backfill plus five daily packets incrementally, writes run logs, moves loaded files to done, and proves idempotency by loading 0 new rows on rerun. Final reconciliation returns exactly to 149116 rows and 698812.33 revenue.

Phase 3 is governance, planned next: data catalogue, lineage, access control, privacy and GDPR judgement, retention and data quality ownership. Azure and Microsoft Fabric rebuild follows the local pipeline, medallion layers, dbt style models with tests, GitHub Actions CI and AI assistance behind human decision gates, with a decision log showing suggestions accepted, changed or rejected and my reasoning.

Everything is documented step by step in docs so anyone can replicate the project from scratch, with expected results, gotchas and what went wrong. Code explanation and logic live in code-logs. Workbooks, scripts and screenshots show progression day by day. Target finish for all three phases is 31 Dec 2026.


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

## Day 7, medallion layers, tests, scheduling and Power BI gold model, 15 Dec 2026

I built bronze, silver and gold schemas in DuckDB. Bronze holds 149361 raw rows, silver and gold fact_sales hold 149116 clean rows, and revenue reconciles to 698812.33. Nine automated tests passed for row counts, revenue, uniqueness, blank keys and fact to dimension relationships. A daily runner builds the medallion layers and runs the tests, scheduled in Windows Task Scheduler for 06:00 every day and proved with a manual scheduled run. I exported the gold tables to CSV and built a Power BI Gold Model page showing 698.81K revenue, 149.116K transactions, store revenue, product category revenue and monthly revenue.

Scripts: create_medallion.py, test_medallion.py, run_daily_pipeline.py, export_gold.py. Full steps: [docs/day7-medallion-tests-scheduling-powerbi.md](docs/day7-medallion-tests-scheduling-powerbi.md). Code log: [code-logs/code-log-day7.md](code-logs/code-log-day7.md).

![Day 7 medallion output](images/day7-medallion-output.png)
![Day 7 tests passed](images/day7-tests-passed.png)
![Day 7 scheduled run log](images/day7-scheduled-run-log.png)
![Day 7 Power BI Gold Model](images/day7-gold-model-powerbi.png)

## Day 8, GitHub Actions CI, 17 Dec 2026

I added GitHub Actions CI so the medallion pipeline logic is checked automatically on every push and pull request. Because the full solid data and DuckDB file are not stored in GitHub, CI uses an 8 row fixture with 1 duplicate, 1 blank unit_price and 1 blank transaction_qty. Expected results are bronze 8, silver 5, gold 5 and revenue 31.5. The workflow installs dependencies, copies the fixture into landing, builds bronze, silver and gold, then runs 9 tests for row counts, revenue, duplicates, blank keys and orphan dimension rows. GitHub Actions passed in 36 seconds. Full steps: docs/day8-github-actions-ci.md. Code log: code-logs/code-log-day8.md.

![Day 8 GitHub Actions CI passing](images/day8-ci-passing-badge.png)

## Day 9, Solid Data Generation, 18 Dec 2026

I added generate_solid_data.py so anyone can recreate the solid data from the clean CSV. With a fixed seed it adds 137 exact duplicate rows, 63 blank unit_price rows, 28 blank transaction_qty rows and 17 blank store_location rows, giving 149361 solid rows from 149116 clean rows. I ran the generated file through the medallion pipeline and cleaning returned 149116 rows and 698812.33 revenue, with all 9 medallion tests passing.

![Day 9 solid data generation](images/day9-solid-data-generation.png)

## Day 10: dbt-style models and forecast human gate

I organised the SQL into dbt-style staging and marts: `models/staging/stg_sales.sql` cleans naming and revenue, then `models/marts/` holds `fact_sales` with `dim_store`, `dim_product` and `dim_date`, and `models/schema.yml` describes unique and not-null tests. Honest label: this is dbt-style modelling, not production dbt — I will only claim a production dbt setup once a `dbt run` is verified.

For forecasting, `ai_forecast_gate.py` fits a simple linear trend to daily revenue from `fact_sales`. The slope is 20.84 per day, giving a July forecast of 188,171 with a range of 178,762 to 197,580, and a human approves the forecast before it is used. Limitation: this simple trend excludes weekday seasonality, so the slope and range are a guide, not a promise.

Docs: [dbt-style models](docs/day10-dbt-style-models.md) · [forecast human gate](docs/day10-ai-forecast-human-gate.md) · [code log](code-logs/code-log-day10.md)

![Day 10 dbt-style models and forecast human gate](images/day10-dbt-forecast-human-gate.png)

## Day 11 Microsoft Fabric rebuild

I rebuilt the pipeline in Microsoft Fabric Lakehouse with a Data Factory pipeline and PySpark notebook. Bronze 149361 rows, silver 149116 rows, revenue 698812.33, gold dim_store 3, dim_product 80, dim_date 181, fact_sales 149116. Duplicate, blank key and orphan checks returned 0. Full detail in docs/day11-fabric-rebuild.md.
