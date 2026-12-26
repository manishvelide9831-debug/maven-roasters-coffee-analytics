# Day 11 Microsoft Fabric rebuild

Problem: coffee shop managers could not trust sales data or see which stores, products and times drove revenue because duplicates and blank fields broke reporting.

I rebuilt Maven Roasters in Microsoft Fabric. I uploaded the solid CSV to Lakehouse Files/Landing, built Pipeline pl_bronze_load with retry 2 and overwrite, and loaded dbo.bronze_sales with 149361 rows.

In Notebook nb_silver_gold I cast types, removed blank bad rows, used ROW_NUMBER to deduplicate transaction_id, calculated revenue, and wrote dbo.silver_sales with 149116 rows and revenue 698812.33 from 2023-01-01 to 2023-06-30.

Gold star schema: dim_store 3, dim_product 80, dim_date 181, fact_sales 149116, revenue 698812.33. Duplicate IDs, blank keys, orphan stores and orphan products all checked 0. Store and product category segmentation showed business health from the same trusted tables.

Next phase: business health recommendations, AI anomaly reporting, shared frameworks, presentation story and a real dbt run. I paused the F2 capacity after the session to control cost.
