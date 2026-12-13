import pandas as pd

df = pd.read_csv("landing/Coffee Shop Sales solid data.csv")

print("shape before cleaning", df.shape)
print(df.head())
print(df.columns.tolist())
print(df.dtypes)

df["transaction_date"] = pd.to_datetime(df["transaction_date"], format="%d-%m-%Y")
print("date range", df["transaction_date"].min(), df["transaction_date"].max())
print("duplicates", df["transaction_id"].duplicated().sum())
print("blanks", df.isna().sum().sum())

bad_rows = df[df.isna().any(axis=1)]
print("rows with blanks", len(bad_rows))

df = df.drop_duplicates(subset="transaction_id", keep="first")
print("shape after dedupe", df.shape)

df = df.dropna()
print("shape after removing blanks", df.shape)

df["revenue"] = df["transaction_qty"] * df["unit_price"]
print("revenue total", round(df["revenue"].sum(), 2))
print("duplicates after cleaning", df["transaction_id"].duplicated().sum())
print("blanks after cleaning", df.isna().sum().sum())