# maven-roasters-coffee-analytics
Coffee shop sales analysis for Maven Roasters, Jan to Jun 2023. Excel and Power BI portfolio project.
Status: Work in progress, Phase 1 of 3, finishing 31 December 2026. Updated as I go.
About this project
For this project I used the Maven Roasters coffee shop sales dataset, which covers 1 January to 30 June 2023 and has 149,116 transactions across 11 columns. I set up Power BI Desktop, Git and GitHub, then explored the data in Excel. I added a Revenue column (quantity × unit price) and a Month column, after finding and fixing a date problem where Excel had read the dates month-first. Then I built my first pivot table showing revenue by month: January $81,677.74, February $76,145.19, March $98,834.68, April $118,941.08, May $156,727.76 and June $166,485.88, for a total of $698,812.33. The workbook is saved in this repo.

Day 2 — Cleaning (9 Dec 2026): checked 149,116 transaction_ids — 0 duplicates; checked all 11 columns — 0 blank cells; checked ranges — quantity 1–8, unit price $0.80–$45.00, times 06:00–20:59. Dates were day-first (DD-MM-YYYY) and had been read month-first by Excel, so I repaired them in a Fixed Date column before rebuilding Month. Saved the clean workbook as a new file and kept the original CSV untouched.
