# Day 7 code log

I designed the main data with duplicates and blanks to make it realistic, like real till data.

## Medallion layers

I created create_medallion.py to build bronze, silver and gold schemas in DuckDB. Bronze keeps the raw solid data with 149361 rows. Silver removes blank key rows and duplicate transaction ids, leaving 149116 rows. Gold contains dim_store with 3 rows, dim_product with 80 rows, dim_date with 181 rows and fact_sales with 149116 rows.

Silver revenue and gold revenue both reconcile to 698812.33. Duplicate transaction ids, blank key rows, orphan store rows and orphan product rows are all zero. The date range is 2023-01-01 to 2023-06-30, with 17314 January rows and 35352 June rows.

The first run failed because DuckDB had already read transaction_date as a DATE, so strptime expected text and rejected the value. I corrected the line to cast transaction_date as DATE and reran the script successfully.

## Automated tests

I created test_medallion.py with nine assertions for row counts, revenue reconciliation, uniqueness, blank keys and relationships between fact and dimension tables. All nine tests passed.

## Reproducibility

I added requirements.txt with pandas 2.3.3 and duckdb 2.0.1. I added .gitignore for the generated DuckDB file, logs, done files, quarantine files, Python cache files and Excel lock files.

## Scheduling

I created run_daily_pipeline.py to run create_medallion.py and then test_medallion.py, stop on failure and write a timestamped log. I scheduled it in Windows Task Scheduler as Maven Roasters Daily Pipeline at 06:00 every day. A manual Run from Task Scheduler completed with exit code 0 for both steps.

## Gold exports and Power BI

No DuckDB ODBC driver was installed, so I created export_gold.py to export fact_sales, dim_store, dim_product and dim_date from the gold schema to CSV. I loaded the exports into a Day 7 Power BI dashboard copy, corrected automatic relationships, and built a Gold Model page showing 698.81K revenue, 149.116K transactions, store revenue totalling 698812.33, revenue by product category and revenue by month. Refresh kept the values unchanged.
