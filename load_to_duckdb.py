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