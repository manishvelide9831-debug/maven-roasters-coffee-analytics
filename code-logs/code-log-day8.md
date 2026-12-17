# Code log, Day 8 GitHub Actions CI

## tests/fixtures/coffee_sales_ci.csv

Logic: I designed a tiny dataset with known failures. Five rows are clean, one row duplicates transaction 5, one row has blank unit_price and one row has blank transaction_qty.

Where it connects: GitHub Actions copies this fixture into landing as Coffee Shop Sales solid data.csv, which is the input filename create_medallion.py already expects.

Why it connects there: reusing the existing pipeline entry point proves the real code path instead of creating a separate test only pipeline.

Where it is useful: it tests duplicate removal, blank removal, revenue calculation and gold relationships in seconds.

Why this method: expected results are known before execution, bronze 8, silver 5, gold 5 and revenue 31.5, so the test can fail clearly if logic changes.

## test_ci_medallion.py

Logic: the script opens maven_roasters.duckdb read only, runs SQL checks against bronze, silver and gold, prints PASS or FAIL with actual and expected values, and uses assert so any mismatch stops CI with a failure.

Where it connects: it runs immediately after create_medallion.py in the GitHub Actions workflow.

Why it connects there: the database must be built before its tables can be checked.

Where it is useful: it protects row counts, revenue reconciliation, uniqueness, blank keys and fact to dimension relationships.

Why this method: the checks mirror the Day 7 medallion tests but use fixture sized expected values, keeping CI fast and repeatable.

## .github/workflows/ci.yml

Logic: push and pull_request events start one test job on Ubuntu. The job checks out the repo, sets up Python 3.12, installs requirements.txt, prepares the landing fixture, builds the medallion layers and runs the CI tests.

Where it connects: GitHub reads workflow files from .github/workflows and runs them automatically.

Why it connects there: that folder is GitHub Actions standard location, so no manual trigger is needed after each push.

Where it is useful: every code change gets the same checks on a clean machine, not only on my laptop.

Why this method: a clean runner catches missing files and missing dependencies that a local run can hide.

## Execution

Local temporary test:

1. Create ci_local_test/landing.
2. Copy create_medallion.py and test_ci_medallion.py into ci_local_test.
3. Copy the fixture into ci_local_test/landing as Coffee Shop Sales solid data.csv.
4. Run python create_medallion.py.
5. Run python test_ci_medallion.py.
6. Expected output is bronze 8, silver 5, gold 5, revenue 31.5 and All CI medallion tests passed.
