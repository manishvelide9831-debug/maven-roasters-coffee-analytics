# Code log, Day 6, Phase 2 Python cleaning

Date: 13 Dec 2026

I designed the main data with duplicates and blanks to make it realistic, like real till data. The main file is Coffee Shop Sales solid data.csv in the landing folder. It contains 149,361 rows and 11 columns, with 137 duplicate transaction_id rows and 108 blank cells across unit_price, transaction_qty and store_location. My cleaning code must find these problems, remove them, and return to 149,116 clean rows with revenue total 698812.33, matching my Phase 1 Excel and Power BI total.

## explore.py

```python
import pandas as pd

df = pd.read_csv("landing/Coffee Shop Sales solid data.csv")

print("shape before cleaning", df.shape)
print(df.head())
print(df.columns.tolist())
print(df.dtypes)

df["transaction_date"] = pd.to_datetime(df["transaction_date"], format="%d-%m-%Y")
print("date range", df["transaction_date"].min(), df["transaction_date"].max())
print("duplicates", df["transaction_id"].duplicated().sum())
print("blanks", df.isna().sum().sum())

bad_rows = df[df.isna().any(axis=1)]
print("rows with blanks", len(bad_rows))

df = df.drop_duplicates(subset="transaction_id", keep="first")
print("shape after dedupe", df.shape)

df = df.dropna()
print("shape after removing blanks", df.shape)

df["revenue"] = df["transaction_qty"] * df["unit_price"]
print("revenue total", round(df["revenue"].sum(), 2))
print("duplicates after cleaning", df["transaction_id"].duplicated().sum())
print("blanks after cleaning", df.isna().sum().sum())
```

## Explanation and logic

Import and read: pandas loads the solid data CSV from the landing folder. This is the pipeline entry point. The pipeline reads only from landing, so the main data source is clear and originals elsewhere stay untouched.

Shape, head, columns and dtypes: first checks before touching the data. Expected shape before cleaning is 149361 rows and 11 columns. I check the starting point, exact column names and data types first, because cleaning results must be compared against a known baseline. This is reconciliation.

Date conversion: I convert transaction_date with explicit format day, month, year. I tell Python the exact format instead of letting it guess. This prevents the month first bug I found in Excel, where 12 May was read as 5 December. Expected date range is 2023-01-01 to 2023-06-30. Real dates are needed later for the DuckDB date column, text dates are not enough.

Duplicates and blanks count: expected duplicates 137 and blanks 108. I measure the problem before fixing it, because a pipeline log must report how many rows were rejected, not silently delete them.

Bad rows selection: I select rows where any column is blank. Expected rows with blanks is 108, because each bad row has one blank cell. These rows are quarantine candidates. In production they will be written to the quarantine folder instead of dropped silently. In this exploration step I print the count as proof.

Drop duplicates: I drop duplicates on transaction_id and keep the first copy. The same transaction sent twice should count once. Expected shape after dedupe is 149224 rows, which is 149361 minus 137. I dedupe on the unique key, not the whole row, because transaction_id is the identity of a sale.

Drop blanks: I remove rows with any blank value. Expected shape after removing blanks is 149116 rows and 11 columns, back to the clean count. A row with missing price, quantity or store cannot be trusted and revenue cannot be calculated correctly. In production these rows go to quarantine with a log entry.

Revenue column and total: revenue equals transaction_qty multiplied by unit_price, the same formula I used in Excel. Expected revenue total is 698812.33, matching Phase 1 exactly. This is the final reconciliation proof that cleaning restored the truth.

Final checks: duplicates after cleaning 0 and blanks after cleaning 0. This proves cleaning is complete and the data is ready for the DuckDB load in the next step.

## Verified output, 13 Dec 2026

shape before cleaning (149361, 11)
date range 2023-01-01 to 2023-06-30
duplicates 137
blanks 108
rows with blanks 108
shape after dedupe (149224, 11)
shape after removing blanks (149116, 11)
revenue total 698812.33

Cleaning restored the exact Phase 1 row count and revenue total. Day 6 complete. Next step was DuckDB database load, completed the same day below.
# DuckDB load, Day 6 continued

Date: 13 Dec 2026

I installed DuckDB with pip and checked the version, 2.0.1. DuckDB is a database inside one file, no server needed. My pipeline pattern is landing CSV, Python cleaning, DuckDB storage, then SQL and Power BI read from the database instead of the raw CSV.

## load_to_duckdb.py

```python
import pandas as pd
import duckdb

df = pd.read_csv("landing/Coffee Shop Sales solid data.csv")
df["transaction_date"] = pd.to_datetime(df["transaction_date"], format="%d-%m-%Y")
df = df.drop_duplicates(subset="transaction_id", keep="first")
df = df.dropna()
df["revenue"] = df["transaction_qty"] * df["unit_price"]
print("clean shape", df.shape)
print("clean revenue", round(df["revenue"].sum(), 2))

con = duckdb.connect("maven_roasters.duckdb")
con.execute("DROP TABLE IF EXISTS sales")
con.execute("CREATE TABLE sales AS SELECT * FROM df")
print(con.execute("SELECT COUNT(*) FROM sales").fetchone())
print(con.execute("SELECT ROUND(SUM(revenue), 2) FROM sales").fetchone())
print(con.execute("SELECT store_location, COUNT(*) AS transactions, ROUND(SUM(revenue), 2) AS revenue FROM sales GROUP BY store_location ORDER BY revenue DESC").fetchall())
con.close()
```

## Explanation and logic

Cleaning block: same rules as explore.py, explicit date conversion, dedupe on transaction_id, drop blank rows, revenue equals quantity multiplied by unit price. The pipeline repeats cleaning every run with no manual steps. Landing solid data goes in, clean dataframe comes out. I kept this in a separate file because explore.py proves cleaning and load_to_duckdb.py is the production load step. Separation of concerns.

DuckDB connect: creates maven_roasters.duckdb in the project folder if it does not exist, opens it if it exists. The database is one portable file. This connects the Python script to database storage. I chose DuckDB because SQL analytics are fast, no server is needed, and the Fabric Lakehouse version later will mirror the same tables.

Drop table if exists: removes the old sales table before reload. Rerunning the script replaces the table cleanly with no duplicate load. This is idempotency, running twice gives the same result, so a scheduler rerun after failure is safe.

Create table as select from df: DuckDB reads the pandas dataframe directly and creates the sales table with all columns including revenue and real dates. No manual column typing, so no typing errors. The dataframe was already validated, types carry over.

Count and revenue queries: SQL count and sum inside the database. Expected 149116 rows and 698812.33 revenue. This proves the load is complete with reconciliation inside the database, not only in Python. Power BI will read these same numbers later.

Store query: group by store_location, count transactions, sum revenue, order highest first. This matches my Excel Analysis 3 store comparison. SQL replaces the pivot table for the same business question, using the database method.

Close connection: releases the database file lock so Power BI and the next run can open the file.

## Verified output, 13 Dec 2026

clean shape (149116, 12)
clean revenue 698812.33
database count 149116
database revenue 698812.33
Hell's Kitchen 50735 transactions, 236511.17 revenue
Astoria 50599 transactions, 232243.91 revenue
Lower Manhattan 47782 transactions, 230057.25 revenue

Database file maven_roasters.duckdb created in the project folder. DuckDB load complete on Day 6. Next step is the star schema, fact_sales with dim_store, dim_product and dim_date.

# Star schema, Day 6 continued

I created create_star_schema.py in the project root, same level as explore.py and load_to_duckdb.py, so terminal paths connect correctly. Subfolders keep separate jobs, landing, done, quarantine, logs, code-logs, data and Screenshots.

Star schema idea: one fact table in the centre, dimension tables around it. Fact holds numbers, quantity, price and revenue. Dimensions hold descriptions, store name, product name and date parts. Store name is stored 3 times in dim_store, not 149116 times in the fact table. Power BI filters by dimension and sums the fact. This is Kimball modelling, the industry standard for analytics warehouses.

dim_store: distinct store_id and store_location from sales, 3 rows, Astoria store 3, Lower Manhattan store 5, Hell's Kitchen store 8. One row per store, store_id is the key fact_sales joins on.

dim_product: distinct product_id, category, type and detail, 80 rows, matching my Phase 1 product count. One row per product, fact product_id joins here for category analysis.

dim_date: distinct transaction_date with year, month, day and weekday name extracted, 181 rows from 2023-01-01 to 2023-06-30. Date intelligence in one table for monthly trend and weekday analysis.

fact_sales: transaction_id, date, time, store_id, product_id, quantity, unit_price and revenue. No store name, no product name, only keys and numbers. Grain is one row per transaction. 149116 rows, revenue 698812.33.

Join proof: fact_sales joined to dim_store on store_id, grouped by store_location, returned Hell's Kitchen 50735 transactions and 236511.17 revenue, Astoria 50599 and 232243.91, Lower Manhattan 47782 and 230057.25. Star schema reconstructs the original answers exactly.

Verified output 13 Dec 2026: dim_store 3, dim_product 80, dim_date 181, fact_sales 149116, fact revenue 698812.33.

# Production pipeline simulation, Day 6 continued

I split the solid data into a backfill file to 25 Jun 2023 and five daily packets, 26 to 30 Jun 2023, using split_daily_files.py. Split counts: backfill 143703 rows, 26 Jun 1199, 27 Jun 1279, 28 Jun 1071, 29 Jun 1010, 30 Jun 1099. Total 149361 rows, matching the solid data file. Bad rows are scattered across packets like real till data.

I built load_sales.py as the production pipeline. It finds CSV packet files in landing, excluding the solid data main file, processes them in sorted order, converts dates with explicit day month year format, separates blank rows to quarantine, drops blanks, dedupes on transaction_id inside the file and against transaction_ids already in the database, calculates revenue, inserts clean rows into sales_pipeline in DuckDB, writes a timestamped line to logs/pipeline.log with file name, rows in, loaded and quarantined counts, then moves the processed file to done. Running the same file again adds zero rows because existing transaction_ids are filtered out. This is idempotency.

Verified simulation runs, 13 Dec 2026:
Backfill rows_in 143703, loaded 143470, quarantined 101, duplicates removed 132, pipeline total 143470, revenue 672299.81.
26 Jun rows_in 1199, loaded 1195, quarantined 1, duplicates removed 3, total 144665, revenue 678175.71.
27 Jun rows_in 1279, loaded 1277, quarantined 1, duplicate removed 1, total 145942, revenue 684151.36.
28 Jun rows_in 1071, loaded 1070, quarantined 1, total 147012, revenue 688880.26.
29 Jun rows_in 1010, loaded 1009, quarantined 1, total 148021, revenue 693331.01.
30 Jun rows_in 1099, loaded 1095, quarantined 3, duplicate removed 1, final total 149116, final revenue 698812.33.

Incremental pipeline loading returned the exact Phase 1 row count and revenue total. Core local Phase 2 pipeline complete on Day 6.

Idempotency proof: rerunning sales_2023-06-30.csv loaded 0 new rows, pipeline total stayed 149116, revenue stayed 698812.33, quarantined 3 again. Pipeline log shows backfill, five daily packets and rerun lines with timestamps, rows in, loaded and quarantined counts. Day 6 complete.
