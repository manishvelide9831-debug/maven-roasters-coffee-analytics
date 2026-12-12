# 06 — Power BI Dashboard 1 and Analysis 4: forecasting (Day 4, Fri 11 Dec 2026)

**Dataset/tools:** Day 3 workbook (`Coffee Shop Sales - Day 3.xlsx`), Power BI
Desktop, Excel for the web.
**Done when:** dashboard with verified KPI cards, monthly and weekday charts,
daily line with July forecast; Excel backtest with three methods and measured
errors; July forecast presented as a range.

## Part A — Power BI Dashboard 1

1. Power BI Desktop → Get data → Excel workbook → Day 3 file. In Navigator,
   tick only the **in** sheet → **Transform Data**.
2. Power Query: Home → **Use First Row as Headers**. Remove the leftover
   Day 2 check column (named `1`, values 8, 0.8, 45, store counts
   50735/50599/47782, 0, nulls): right-click header → Remove. 17 → 16 columns.
   Keep Hour. Close & Apply.
3. KPI cards (Card visual, the 123 icon):
   - Revenue dragged onto card: **$698.81233K** (exact $698,812.33; new card
     visual abbreviates, no Display units setting). Revenue formatted currency,
     comma, 2 decimals in Column tools.
   - transaction_id dragged onto card defaults to Sum (11bn — adding ID
     numbers). Change field-well aggregation to **Count**: **149.116K**.
   - AOV measure, Modeling → New measure:
     `AOV = DIVIDE(SUM('in'[Revenue]), COUNT('in'[transaction_id]))`
     Card shows **4.69** after formatting to currency, 2 decimals
     (unformatted it showed $4.686367190643527).
4. Monthly chart: Clustered column, Month → X-axis, Revenue → Y-axis. Month
   defaults to date hierarchy (single 2023 bar); pill dropdown → choose
   **Month**, not Date Hierarchy. Six bars Jan–Jun 2023, Feb shortest,
   Jun tallest.
5. Weekday chart: first Modeling → New column
   `WeekdayNum = WEEKDAY('in'[Fixed Date], 2)` (Mon=1…Sun=7), then select
   Weekday → Column tools → Sort by column → WeekdayNum. Clustered column,
   Weekday → X-axis, Revenue → Y-axis. Seven level bars, Saturday lowest.
6. Daily line + forecast: Line chart, Fixed Date → X-axis (pill dropdown →
   Fixed Date itself, not hierarchy), Revenue → Y-axis. Analytics pane →
   Forecast On, length 31 days, 95% confidence. July extension with shaded
   band, about $5.5K–$6K/day.
7. Layout: title text box on top ("Maven Roasters - Sales Dashboard
   (Jan - Jun 2023)", bold 20), KPI row (revenue, transactions, AOV),
   monthly left / weekday right, forecast full width at bottom. Save .pbix.

## Part B — Excel forecasting backtest

Question: if June 2023 had not happened yet, how well could January–May
predict it? The measured error sets how much to trust the July forecast.

1. Pivot from **in**: Fixed Date → Rows, Revenue → Values (Sum). 181 daily
   totals, Grand Total $698,812.33.
2. New sheet **Forecast**. Paste Values the daily table into A1:B182
   (Date, Daily revenue; exclude Grand Total). C Day number 1–181.
   D Weekday `=TEXT(A2,"dddd")` filled down.
3. Method A (May average): May = rows 122–152, June = rows 153–182.
   G2 `=AVERAGE(B122:B152)` = 5055.734; G3 `=G2*30` = 151672;
   G4 `=SUM(B153:B182)` = 166485.9; error `=(G3-G4)/G4` = **-8.90%**.
4. Method B (linear trend): E1 Trend forecast,
   E2 `=FORECAST.LINEAR(C2,$B$2:$B$152,$C$2:$C$152)` filled to E182
   (trained Jan–May only). June `=SUM(E153:E182)` = 159526,
   error **-4.18%**. Slope about +$19.80/day.
5. Method C (trend + weekday): H Residual `=B2-E2` to H182.
   I Method C forecast
   `=E2+AVERAGEIF($D$2:$D$152,D2,$H$2:$H$152)` to I182.
   June `=SUM(I153:I182)` = 159468.9, error **-4.21%**.
   Daily MAPE: J153 `=ABS(I153-B153)/B153` to J182,
   `=AVERAGE(J153:J182)` = **8.08%**.
6. July forecast, retrained on all 181 days: July dates rows 183–213
   (A183 `=A182+1`, never type the date), day numbers 182–212, weekday
   formula. E183 `=FORECAST.LINEAR(C183,$B$2:$B$182,$C$2:$C$182)` to E213.
   L Full trend `=FORECAST.LINEAR(C2,$B$2:$B$182,$C$2:$C$182)` to L182;
   M Full residual `=B2-L2` to M182.
   I183 `=E183+AVERAGEIF($D$2:$D$182,D183,$M$2:$M$182)` to I213.
   July total `=SUM(I183:I213)` = **188242.5**.

**Takeaway:** trend halves the error vs May average; weekday adjustment adds
almost nothing because demand is steady all week (Day 3 finding). All methods
under-predicted June as growth accelerated, so July is about **$188k ±5%**,
not a single exact number. Power BI's forecast (exponential smoothing with
seasonality) lands in the same area, about $5.5K–$6K/day.

## What went wrong

- Navigator showed Column1/Column2; first row held the real names. Fixed with
  Use First Row as Headers (maximise window to see the button; File tab is
  always blue, the ribbon was already Home).
- Revenue card abbreviated to 698.81K; new card visual has no Display units
  in Format pane or Column tools. Exact value correct, display in thousands.
- transaction_id card defaulted to Sum = 11bn. Changed to Count.
- Month and Fixed Date defaulted to date hierarchy (2023 bar / Year axis).
  Pill dropdown → field itself.
- Title text box could not be dragged or deleted on canvas and hid behind
  visuals. Deleted via View → Selection pane; second attempt moved with
  Esc to select, then Shift + arrow keys.
- Forecast dates pasted as serial numbers (44927), then month-first display
  (6/30/2023) from English (United States) locale. Formatted dd/mm/yyyy.
- Typing 01/07/2023 parsed as 7 January. Fixed with `=A182+1`.
- Method A formula first typed into label column F3 instead of G3.
- Percentage button not visible on Home ribbon; used Ctrl+Shift+% and
  Format Cells (Ctrl+1).
- July forecast first 189430.4 vs check 188243: weekday adjustment used
  residuals from the Jan–May trend while July trend was retrained on Jan–Jun
  (mixed models). Fixed with Full trend/Full residual columns: 188242.5.

## Forecast vs actual chart (Day 5, 12 Dec 2026)

I built this on a new sheet named Forecast chart so the Forecast sheet stays clean. Headings in A1 to D1: Date, Actual, Method B trend, Method C trend. Row 2 formulas: A2 =Forecast!A153, B2 =Forecast!B153, C2 =Forecast!E153, D2 =Forecast!I153. Expected 01/06/2023, 5227, 5030.39, 5025.66. I selected A2 to D31 and used Ctrl+D to fill down thirty rows. Expected last row 30/06/2023, 5481.32, 5604.68, 5563.85. Then I selected A1 to D31, Insert, Line Chart, plain Line, title June 2023 forecast vs actual (backtest), vertical axis starting at 0. My first formulas pointed at columns C and D and gave day number 152 and Thursday. I found the mistake from those values, corrected the formulas, and the results came out right. The x axis labelled every second day, I widened the chart and all 30 dates showed.

Learning: all three methods under predicted June by 4 to 9 percent because growth accelerated beyond the January to May trend. Weekday adjustment barely changed the result, minus 4.21 percent against minus 4.18 percent for trend alone, so weekday pattern is weak in this data. Daily actuals are noisy, with a sharp dip on 28 and 29 June, which a trend model cannot predict. A forecast should be presented as a range, not a single number, which is why July is shown as about 188k plus or minus 5 percent.

## Dashboard 2 (Day 5, 12 Dec 2026)

I added a new page named Dashboard 2 and fixed the Dashboard 1 title spacing. Peak hour chart: clustered column, Hour on X-axis, Sum of Revenue on Y-axis, store_location in Legend, title Revenue by hour and store. Peak is 10am at every store, Astoria has no sales at 6 and 20. Category chart: clustered bar, product_category on Y-axis, Sum of Revenue on X-axis, title Revenue by product category. Coffee 269952.45, Tea 196405.95, coffee plus tea 66.7 percent of revenue.
