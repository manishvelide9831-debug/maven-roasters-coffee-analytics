import duckdb

con = duckdb.connect("maven_roasters.duckdb")

con.execute("CREATE SCHEMA IF NOT EXISTS bronze")
con.execute("CREATE SCHEMA IF NOT EXISTS silver")
con.execute("CREATE SCHEMA IF NOT EXISTS gold")

con.execute("""
CREATE OR REPLACE TABLE bronze.sales_raw AS
SELECT *
FROM read_csv_auto(
    'landing/Coffee Shop Sales solid data.csv',
    header = true
)
""")

con.execute("""
CREATE OR REPLACE TABLE silver.sales_clean AS
SELECT *
FROM (
    SELECT
        transaction_id,
        CAST(transaction_date AS DATE) AS transaction_date,
        transaction_time,
        transaction_qty,
        store_id,
        store_location,
        product_id,
        unit_price,
        product_category,
        product_type,
        product_detail,
        transaction_qty * unit_price AS revenue,
        ROW_NUMBER() OVER (
            PARTITION BY transaction_id
            ORDER BY transaction_date
        ) AS row_number
    FROM bronze.sales_raw
    WHERE transaction_qty IS NOT NULL
      AND unit_price IS NOT NULL
      AND store_location IS NOT NULL
)
WHERE row_number = 1
""")

con.execute("""
CREATE OR REPLACE TABLE gold.dim_store AS
SELECT DISTINCT store_id, store_location
FROM silver.sales_clean
""")

con.execute("""
CREATE OR REPLACE TABLE gold.dim_product AS
SELECT DISTINCT
    product_id,
    product_category,
    product_type,
    product_detail
FROM silver.sales_clean
""")

con.execute("""
CREATE OR REPLACE TABLE gold.dim_date AS
SELECT DISTINCT
    transaction_date AS date,
    YEAR(transaction_date) AS year,
    MONTH(transaction_date) AS month,
    DAY(transaction_date) AS day,
    DAYNAME(transaction_date) AS weekday
FROM silver.sales_clean
""")

con.execute("""
CREATE OR REPLACE TABLE gold.fact_sales AS
SELECT
    transaction_id,
    transaction_date AS date,
    transaction_time,
    store_id,
    product_id,
    transaction_qty,
    unit_price,
    revenue
FROM silver.sales_clean
""")

checks = [
    ("bronze rows", "SELECT COUNT(*) FROM bronze.sales_raw"),
    ("silver rows", "SELECT COUNT(*) FROM silver.sales_clean"),
    ("gold fact rows", "SELECT COUNT(*) FROM gold.fact_sales"),
    ("gold dim_store rows", "SELECT COUNT(*) FROM gold.dim_store"),
    ("gold dim_product rows", "SELECT COUNT(*) FROM gold.dim_product"),
    ("gold dim_date rows", "SELECT COUNT(*) FROM gold.dim_date"),
    ("silver revenue", "SELECT ROUND(SUM(revenue), 2) FROM silver.sales_clean"),
    ("gold revenue", "SELECT ROUND(SUM(revenue), 2) FROM gold.fact_sales"),
    ("duplicate transaction ids", """
        SELECT COUNT(*) FROM (
            SELECT transaction_id
            FROM silver.sales_clean
            GROUP BY transaction_id
            HAVING COUNT(*) > 1
        )
    """),
    ("blank key rows", """
        SELECT COUNT(*)
        FROM silver.sales_clean
        WHERE transaction_qty IS NULL
           OR unit_price IS NULL
           OR store_location IS NULL
    """),
    ("orphan store rows", """
        SELECT COUNT(*)
        FROM gold.fact_sales f
        LEFT JOIN gold.dim_store s ON f.store_id = s.store_id
        WHERE s.store_id IS NULL
    """),
    ("orphan product rows", """
        SELECT COUNT(*)
        FROM gold.fact_sales f
        LEFT JOIN gold.dim_product p ON f.product_id = p.product_id
        WHERE p.product_id IS NULL
    """),("minimum date", "SELECT MIN(transaction_date) FROM silver.sales_clean"),
("maximum date", "SELECT MAX(transaction_date) FROM silver.sales_clean"),
("January rows", """
    SELECT COUNT(*)
    FROM silver.sales_clean
    WHERE MONTH(transaction_date) = 1
"""),
("June rows", """
    SELECT COUNT(*)
    FROM silver.sales_clean
    WHERE MONTH(transaction_date) = 6
"""),
]

for name, query in checks:
    result = con.execute(query).fetchone()[0]
    print(name, result)

con.close()