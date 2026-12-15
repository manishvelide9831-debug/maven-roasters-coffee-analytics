# Day 7, medallion layers, tests, scheduling and Power BI gold model, 15 Dec 2026

I designed the main data with duplicates and blanks to make it realistic, like real till data.

## What I built

I created bronze, silver and gold schemas in DuckDB. Bronze keeps 149361 raw rows. Silver removes blank key rows and duplicate transaction ids, leaving 149116 rows. Gold contains fact_sales with 149116 rows, dim_store with 3 rows, dim_product with 80 rows and dim_date with 181 rows. Silver and gold revenue both reconcile to 698812.33.

I created nine automated tests for row counts, revenue reconciliation, duplicate transaction ids, blank key rows and orphan store and product relationships. All nine tests passed.

I created a daily runner that builds the medallion layers and runs the tests, stopping on failure and writing a timestamped log. I scheduled it in Windows Task Scheduler for 06:00 every day and ran it once from Task Scheduler to prove the scheduled route works. Both steps returned exit code 0.

I exported the gold tables to CSV because no DuckDB ODBC driver was installed. I loaded fact_sales, dim_store, dim_product and dim_date into a Day 7 copy of the Power BI dashboard, corrected the automatic relationships so fact_sales links actively to each dimension, and built a Gold Model page. The page shows 698.81K revenue, 149.116K transactions, exact store revenue totalling 698812.33, revenue by product category and revenue by month. Refresh kept the values unchanged.

## How to replicate

1. Put Coffee Shop Sales solid data.csv in landing.
2. Install pandas 2.3.3 and duckdb 2.0.1 from requirements.txt.
3. Run python create_medallion.py.
4. Run python test_medallion.py.
5. Run python run_daily_pipeline.py.
6. Run python export_gold.py.
7. Load the four gold_exports CSV files into Power BI and create active many to one relationships from fact_sales to dim_store, dim_product and dim_date.

## What went wrong

The first medallion run failed because DuckDB had already read transaction_date as a DATE, so strptime expected text. I corrected the line to cast transaction_date as DATE.

Power BI automatic relationships linked the old in table to the dimensions and left the fact_sales relationships inactive. I deleted the old table relationships, activated fact_sales to dim_product and dim_store, and added fact_sales date to dim_date date.

The month chart first summed month because month was placed as a value. I moved month to the X-axis and revenue stayed on the Y-axis.
