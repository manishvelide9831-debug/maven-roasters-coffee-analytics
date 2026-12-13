import pandas as pd
import duckdb
import os
import glob
import shutil
from datetime import datetime

con = duckdb.connect("maven_roasters.duckdb")
con.execute("""
CREATE TABLE IF NOT EXISTS sales_pipeline (
    transaction_id INTEGER,
    transaction_date DATE,
    transaction_time VARCHAR,
    transaction_qty DOUBLE,
    store_id INTEGER,
    store_location VARCHAR,
    product_id INTEGER,
    unit_price DOUBLE,
    product_category VARCHAR,
    product_type VARCHAR,
    product_detail VARCHAR,
    revenue DOUBLE
)
""")

files = [f for f in glob.glob("landing/*.csv") if "solid data" not in f]
print("files to load", files)

for file in sorted(files):
    df = pd.read_csv(file)
    rows_in = len(df)
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], format="%d-%m-%Y")
    bad = df[df.isna().any(axis=1)]
    df = df.dropna()
    df = df.drop_duplicates(subset="transaction_id", keep="first")
    existing = con.execute("SELECT transaction_id FROM sales_pipeline").fetchdf()
    df = df[~df["transaction_id"].isin(existing["transaction_id"])]
    df["revenue"] = df["transaction_qty"] * df["unit_price"]
    con.execute("INSERT INTO sales_pipeline SELECT * FROM df")
    if len(bad) > 0:
        bad.to_csv(f"quarantine/bad_rows_{os.path.basename(file)}", index=False)
    with open("logs/pipeline.log", "a") as log:
        log.write(f"{datetime.now()} file={file} rows_in={rows_in} loaded={len(df)} quarantined={len(bad)}\n")
    shutil.move(file, f"done/{os.path.basename(file)}")
    print(file, "rows_in", rows_in, "loaded", len(df), "quarantined", len(bad))

print("pipeline total rows", con.execute("SELECT COUNT(*) FROM sales_pipeline").fetchone())
print("pipeline revenue", con.execute("SELECT ROUND(SUM(revenue), 2) FROM sales_pipeline").fetchone())
con.close()