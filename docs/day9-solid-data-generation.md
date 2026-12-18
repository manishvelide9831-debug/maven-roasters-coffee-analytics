# Day 9 Solid Data Generation

I added generate_solid_data.py so anyone can recreate my solid data from the clean CSV without uploading the full dirty file to GitHub.

The script keeps the clean original untouched. With a fixed seed it adds 137 exact duplicate rows, 63 rows with blank unit_price, 28 rows with blank transaction_qty and 17 rows with blank store_location. That is 245 bad rows added.

Expected output:
clean_rows=149116
solid_rows=149361
exact_duplicate_rows=137
bad_rows_added=245
blank_unit_price=63
blank_transaction_qty=28
blank_store_location=17

Cleaning proof: remove blank key rows and exact duplicates, result returns 149116 rows and revenue 698812.33.

Run from project root:
python generate_solid_data.py

Default input Coffee Shop Sales.csv. Default output landing/Coffee Shop Sales solid data.csv, which feeds the medallion pipeline bronze layer.

What went wrong: my first version blanked fields in original rows, giving 149253 rows and losing clean revenue. I corrected it by adding blank copies as extra bad rows, keeping every clean row intact.
