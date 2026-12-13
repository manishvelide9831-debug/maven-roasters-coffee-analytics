import duckdb

con = duckdb.connect("maven_roasters.duckdb")

con.execute("DROP TABLE IF EXISTS fact_sales")
con.execute("DROP TABLE IF EXISTS dim_store")
con.execute("DROP TABLE IF EXISTS dim_product")
con.execute("DROP TABLE IF EXISTS dim_date")

con.execute("""
CREATE TABLE dim_store AS
SELECT DISTINCT store_id, store_location
FROM sales
ORDER BY store_id
""")

con.execute("""
CREATE TABLE dim_product AS
SELECT DISTINCT product_id, product_category, product_type, product_detail
FROM sales
ORDER BY product_id
""")

con.execute("""
CREATE TABLE dim_date AS
SELECT DISTINCT
    transaction_date AS date,
    YEAR(transaction_date) AS year,
    MONTH(transaction_date) AS month,
    DAY(transaction_date) AS day,
    DAYNAME(transaction_date) AS weekday
FROM sales
ORDER BY date
""")

con.execute("""
CREATE TABLE fact_sales AS
SELECT
    transaction_id,
    transaction_date AS date,
    transaction_time,
    store_id,
    product_id,
    transaction_qty,
    unit_price,
    revenue
FROM sales
""")

print("dim_store", con.execute("SELECT COUNT(*) FROM dim_store").fetchone())
print(con.execute("SELECT * FROM dim_store").fetchall())
print("dim_product", con.execute("SELECT COUNT(*) FROM dim_product").fetchone())
print("dim_date", con.execute("SELECT COUNT(*) FROM dim_date").fetchone())
print("fact_sales", con.execute("SELECT COUNT(*) FROM fact_sales").fetchone())
print("fact revenue", con.execute("SELECT ROUND(SUM(revenue), 2) FROM fact_sales").fetchone())
print(con.execute("""
SELECT s.store_location, COUNT(*) AS transactions, ROUND(SUM(f.revenue), 2) AS revenue
FROM fact_sales f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.store_location
ORDER BY revenue DESC
""").fetchall())

con.close()