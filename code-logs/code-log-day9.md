# Code Log Day 9

Data was designed with duplicates and blanks added to clean data, clean original untouched.

generate_solid_data.py logic: deterministic seed sampling without replacement, separate sampled rows for blank copies and exact duplicates, shuffle final solid data, print proof counts.
Where it connects: clean CSV input, landing solid CSV output, then create_medallion.py bronze.
Why: replicability without uploading full solid data.
Useful: exact dirty counts every run, cleaning proof returns 149116 and 698812.33.
Method: extra bad rows, not damaging clean rows.
