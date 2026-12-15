import duckdb
from pathlib import Path

output = Path("gold_exports")
output.mkdir(exist_ok=True)

con = duckdb.connect("maven_roasters.duckdb", read_only=True)

tables = ["fact_sales", "dim_store", "dim_product", "dim_date"]

for table in tables:
    path = output / f"{table}.csv"
    con.execute(
        f"COPY gold.{table} TO '{path.as_posix()}' (HEADER, DELIMITER ',')"
    )
    count = con.execute(f"SELECT COUNT(*) FROM gold.{table}").fetchone()[0]
    print(table, count, path)

con.close()
print("Gold exports completed")