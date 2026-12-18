"""Generate Maven Roasters solid data from the clean CSV.

Logic: keep clean original untouched, copy it, plant known bad data with a fixed seed.
Where it connects: landing/Coffee Shop Sales solid data.csv feeds create_medallion.py bronze.
Why here: replicability without uploading full solid data to GitHub.
Useful: anyone can recreate exact dirty counts and prove cleaning returns clean totals.
Method: deterministic sampling without replacement, separate row sets for each blank type.
"""
import argparse
from pathlib import Path
import pandas as pd

DUPLICATES = 137
BLANK_UNIT_PRICE = 63
BLANK_TRANSACTION_QTY = 28
BLANK_STORE_LOCATION = 17
SEED = 20261218

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="Coffee Shop Sales.csv")
    parser.add_argument("--output", default="landing/Coffee Shop Sales solid data.csv")
    args = parser.parse_args()
    clean = pd.read_csv(args.input, encoding="utf-8-sig", dtype=str, keep_default_na=False)
    if len(clean) != 149116:
        raise ValueError(f"Expected 149116 clean rows, found {len(clean)}")
    needed = BLANK_UNIT_PRICE + BLANK_TRANSACTION_QTY + BLANK_STORE_LOCATION
    sampled = clean.sample(n=needed + DUPLICATES, random_state=SEED)
    blank_copies = sampled.iloc[:needed].copy()
    duplicate_rows = sampled.iloc[needed:]
    blank_copies.iloc[:BLANK_UNIT_PRICE, blank_copies.columns.get_loc("unit_price")] = ""
    blank_copies.iloc[BLANK_UNIT_PRICE:BLANK_UNIT_PRICE + BLANK_TRANSACTION_QTY, blank_copies.columns.get_loc("transaction_qty")] = ""
    blank_copies.iloc[BLANK_UNIT_PRICE + BLANK_TRANSACTION_QTY:, blank_copies.columns.get_loc("store_location")] = ""
    solid = pd.concat([clean, blank_copies, clean.loc[duplicate_rows.index]], ignore_index=True)
    solid = solid.sample(frac=1, random_state=SEED + 1).reset_index(drop=True)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    solid.to_csv(out, index=False)
    print(f"clean_rows={len(clean)}")
    print(f"solid_rows={len(solid)}")
    print(f"exact_duplicate_rows={solid.duplicated().sum()}")
    print(f"bad_rows_added={len(solid)-len(clean)}")
    print(f"blank_unit_price={(solid['unit_price'] == '').sum()}")
    print(f"blank_transaction_qty={(solid['transaction_qty'] == '').sum()}")
    print(f"blank_store_location={(solid['store_location'] == '').sum()}")
    print(f"output={out}")

if __name__ == "__main__":
    main()
