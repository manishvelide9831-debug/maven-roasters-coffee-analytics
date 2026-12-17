# Day 8, GitHub Actions CI, 17 Dec 2026

## Goal

I added continuous integration so GitHub automatically checks my medallion pipeline logic every time I push code or open a pull request.

## Why I used a small fixture

The full solid data file and DuckDB database are not stored in GitHub. Running the Day 7 tests in CI would fail because those files would not exist on the GitHub runner.

I created an 8 row fixture at tests/fixtures/coffee_sales_ci.csv. It contains 5 clean transactions, 1 duplicate transaction, 1 blank unit_price and 1 blank transaction_qty.

Expected result before running the code:

1. Bronze rows: 8
2. Silver rows: 5
3. Gold fact rows: 5
4. Silver revenue: 31.5
5. Gold revenue: 31.5
6. Duplicate transaction ids after cleaning: 0
7. Blank key rows after cleaning: 0
8. Orphan store rows: 0
9. Orphan product rows: 0

The full 149116 row reconciliation remains the Day 7 local proof. The fixture proves the same cleaning logic quickly on every change.

## Files

1. .github/workflows/ci.yml tells GitHub Actions when and how to run the checks.
2. tests/fixtures/coffee_sales_ci.csv is the small known test dataset.
3. test_ci_medallion.py checks the bronze, silver and gold results.

## How CI runs

1. A push or pull request starts the workflow.
2. GitHub checks out the repository on a clean Ubuntu runner.
3. Python 3.12 is installed.
4. Dependencies are installed from requirements.txt.
5. The fixture is copied into landing with the filename create_medallion.py expects.
6. create_medallion.py builds bronze, silver and gold in DuckDB.
7. test_ci_medallion.py runs 9 checks.
8. A failed check fails the workflow, so broken pipeline logic is visible before it is trusted.

## Local test first

I tested in a temporary ci_local_test folder so the fixture could not replace my full landing data or main DuckDB database. Local output matched the expected numbers and all 9 tests passed.

## Result

GitHub Actions run 2 succeeded in 36 seconds. The first run failed because the workflow file was committed before test_ci_medallion.py existed. The next commit added the test file and the workflow passed.

## What went wrong

I first tried to upload folders through the GitHub web interface. The fixture had to be uploaded into the tests/fixtures path, the workflow into .github/workflows, and the test script into the repository root. Committing the workflow before the test script also created one failed run because CI correctly reported that the test file was missing.
