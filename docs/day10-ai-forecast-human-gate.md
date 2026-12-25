# Day 10 AI forecast human gate
Linear trend calculated daily revenue fact_sales. Slope 20.84 July forecast 188171 range 178762 to 197580. Human approves before use. Limitation weekday seasonality excluded. No hardcoded result.


## What went wrong

My first forecast code hardcoded the July number. That is not forecasting. The code printed an answer it had been given instead of calculating anything from the data.

I rewrote it to read daily revenue from fact_sales and calculate the trend itself. Slope 20.84. July forecast 188,171. Range 178,762 to 197,580.

A person approves the forecast before use. Weekday seasonality is excluded, so the range matters more than the single number.

Lesson I learned: if the code cannot recalculate the answer from the data, it is not a forecast. It is a typed number with code around it.
