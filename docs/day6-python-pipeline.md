# Day 6, Python pipeline, DuckDB and star schema, 13 Dec 2026

Phase 2 started today. I designed the main data with duplicates and blanks to make it realistic, like real till data. The main file is Coffee Shop Sales solid data.csv with 149361 rows, 137 duplicate transaction_id rows and 108 blank cells. Every stage today had to return to 149116 clean rows and revenue 698812.33, matching Phase 1.

## Tools

Python 3.13, pandas 2.3.3, DuckDB 2.0.1, VS Code, PowerShell terminal.

## Folder structure

landing holds incoming files. done holds loaded files. quarantine holds rejected bad rows. logs holds the machine pipeline log. code-logs holds my human code explanation. data holds source preparation. Screenshots holds evidence images. Scripts sit in the project root so terminal paths connect correctly.

## Step 1, cleaning proof, explore.py

Run python explore.py from the project root. The script reads landing/Coffee Shop Sales solid data.csv, checks shape, columns and types, converts transaction_date with explicit day month year format, counts duplicates and blanks, selects bad rows, drops duplicates on transaction_id keeping first, drops blank rows, calculates revenue as quantity multiplied by unit price, then checks duplicates and blanks are zero.

Expected output: shape before cleaning 149361 rows and 11 columns, date range 2023-01-01 to 2023-06-30, duplicates 137, blanks 108, rows with blanks 108, shape after dedupe 149224, shape after removing blanks 149116, revenue total 698812.33.

Screenshot: images/day6-cleaning-output.png

## Step 2, DuckDB load, load_to_duckdb.py

Install DuckDB with pip install duckdb, check version with python -c import duckdb print version. Run python load_to_duckdb.py. The script repeats cleaning, connects to maven_roasters.duckdb, drops the old sales table, creates sales from the dataframe, then runs SQL count, revenue sum and store group by queries inside the database.

Expected output: clean shape 149116 rows and 12 columns including revenue, database count 149116, database revenue 698812.33, Hell's Kitchen 50735 transactions and 236511.17 revenue, Astoria 50599 and 232243.91, Lower Manhattan 47782 and 230057.25.

Screenshot: images/day6-duckdb-load.png

## Step 3, star schema, create_star_schema.py

Run python create_star_schema.py. The script builds dim_store with 3 rows, dim_product with 80 rows, dim_date with 181 rows and fact_sales with 149116 rows. Fact grain is one row per transaction. Fact holds keys and numbers only, dimensions hold descriptions. A join from fact_sales to dim_store reconstructs the store numbers exactly.

Screenshot: images/day6-star-schema.png

## Step 4, daily split, split_daily_files.py

Run python split_daily_files.py. The script splits solid data into backfill to 25 Jun 2023 with 143703 rows and daily packets 26 Jun 1199, 27 Jun 1279, 28 Jun 1071, 29 Jun 1010 and 30 Jun 1099. Total 149361 rows.

## Step 5, production pipeline, load_sales.py

Copy one packet at a time into landing, run python load_sales.py after each copy. The pipeline finds packet CSV files in landing excluding the solid data main file, converts dates explicitly, separates blank rows to quarantine, dedupes inside the file and against transaction_ids already in the database, calculates revenue, inserts into sales_pipeline, writes logs/pipeline.log, then moves the file to done.

Verified runs: backfill loaded 143470, 26 Jun loaded 1195, 27 Jun loaded 1277, 28 Jun loaded 1070, 29 Jun loaded 1009, 30 Jun loaded 1095. Final pipeline total 149116, final revenue 698812.33.

Screenshot: images/day6-pipeline-complete(1).png

## Step 6, idempotency proof

Copy sales_2023-06-30.csv into landing again and run python load_sales.py. Loaded must be 0, total stays 149116, revenue stays 698812.33. Check Get-Content logs/pipeline.log, dir done and dir quarantine.

Screenshot: images/day6-idempotency-and-logs.png

## What went wrong

PowerShell is not Command Prompt. The rename command failed because PowerShell uses Rename-Item. I corrected the command and renamed the folder cleanly. Terminal path also went one level too far to Desktop, so the folder was not found until I moved back into mavencoffeeroasters. Two evidence screenshots were not saved during the first runs, so I reran load_to_duckdb.py and create_star_schema.py, which are idempotent, and saved the outputs with clean names.

## Code log

Full code, explanation, logic and connections: code-logs/code-log-day6.md
