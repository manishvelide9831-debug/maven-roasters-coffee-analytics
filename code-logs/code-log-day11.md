# Code log Day 11

Pipeline pl_bronze_load copy_bronze reads Files/Landing/Coffee Shop Sales solid data.csv as DelimitedText comma header, writes dbo.bronze_sales overwrite, retry 2 interval 30.

Notebook nb_silver_gold reads dbo.bronze_sales, casts transaction_id date quantity store product price, filters blank unit_price transaction_qty store_location, ROW_NUMBER partition transaction_id, revenue quantity times unit_price, writes Delta silver and gold tables, checks duplicates blanks orphans, groups store and product category revenue.

Verified bronze 149361, silver 149116, revenue 698812.33, gold 3 80 181 149116, checks 0.
