import duckdb

con = duckdb.connect("maven_roasters.duckdb", read_only=True)

def check(name, query, expected):
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == expected else "FAIL"
    print(status, name, result, "expected", expected)
    assert result == expected, name

check("bronze rows", "SELECT COUNT(*) FROM bronze.sales_raw", 149361)
check("silver rows", "SELECT COUNT(*) FROM silver.sales_clean", 149116)
check("gold fact rows", "SELECT COUNT(*) FROM gold.fact_sales", 149116)
check("silver revenue", "SELECT ROUND(SUM(revenue), 2) FROM silver.sales_clean", 698812.33)
check("gold revenue", "SELECT ROUND(SUM(revenue), 2) FROM gold.fact_sales", 698812.33)
check("duplicate transaction ids", """
    SELECT COUNT(*) FROM (
        SELECT transaction_id
        FROM silver.sales_clean
        GROUP BY transaction_id
        HAVING COUNT(*) > 1
    )
""", 0)
check("blank key rows", """
    SELECT COUNT(*)
    FROM silver.sales_clean
    WHERE transaction_qty IS NULL
       OR unit_price IS NULL
       OR store_location IS NULL
""", 0)
check("orphan store rows", """
    SELECT COUNT(*)
    FROM gold.fact_sales f
    LEFT JOIN gold.dim_store s ON f.store_id = s.store_id
    WHERE s.store_id IS NULL
""", 0)
check("orphan product rows", """
    SELECT COUNT(*)
    FROM gold.fact_sales f
    LEFT JOIN gold.dim_product p ON f.product_id = p.product_id
    WHERE p.product_id IS NULL
""", 0)

print("All medallion tests passed")
con.close()