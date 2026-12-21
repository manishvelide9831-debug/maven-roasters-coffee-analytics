import duckdb
con = duckdb.connect("maven_roasters.duckdb")
rows = con.execute("select date, sum(revenue) from fact_sales group by date order by date").fetchall()
y = [float(r[1]) for r in rows]
x = list(range(len(y)))
mx = sum(x)/len(x); my = sum(y)/len(y)
slope = sum((a-mx)*(b-my) for a,b in zip(x,y)) / sum((a-mx)**2 for a in x)
intercept = my - slope*mx
forecast = sum(intercept + slope*(len(y)+i) for i in range(31))
print("slope", slope, "July trend forecast", forecast, forecast*0.95, forecast*1.05)
print("Human decision", input("Approve forecast yes no: "))