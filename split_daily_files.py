import pandas as pd
import os

df = pd.read_csv("landing/Coffee Shop Sales solid data.csv")
df["transaction_date"] = pd.to_datetime(df["transaction_date"], format="%d-%m-%Y")

os.makedirs("data/daily", exist_ok=True)

backfill = df[df["transaction_date"] <= "2023-06-25"]
backfill.to_csv("data/daily/sales_backfill_to_2023-06-25.csv", index=False, date_format="%d-%m-%Y")
print("backfill", len(backfill))

for day in ["2023-06-26", "2023-06-27", "2023-06-28", "2023-06-29", "2023-06-30"]:
    packet = df[df["transaction_date"] == day]
    packet.to_csv(f"data/daily/sales_{day}.csv", index=False, date_format="%d-%m-%Y")
    print(day, len(packet))