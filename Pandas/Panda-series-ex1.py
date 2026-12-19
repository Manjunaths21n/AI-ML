import pandas as pd

# ---------- Series with custom index and name --------------

sales=pd.Series([3000, 4500, 2000, 6500, 7000, 3000, 1500],
                 index=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                 name='Sales')



print(sales)

# sales price grater than 5000
print("Sales greater than 5000: \n", sales[sales > 5000])
print("Sales greater than 5000 and less than 7000: \n", sales[(sales > 5000) & (sales < 7000)])
# Use '&' (and '|' for OR) to combine element-wise Series conditions; put each
# comparison in parentheses. Python's 'and'/'or' are for scalar truth values
# and cannot evaluate a whole Series (they raise an ambiguous-truth-value error).
# Use 'and'/'or' for scalar conditions, e.g. if x > 0 and x < 10:

print("Sales on weekends: \n", sales[sales.index.isin(['Sun', 'Sat'])])
print("Sales on weekdays with sales less than 4000: \n", sales[(sales < 4000)&(~sales.index.isin(['Sun', 'Sat']))])

shifted_sales = sales.shift(1)
print("Sales shifted by 1 day: \n", shifted_sales)
print("Difference between shifted sales (previous day) and actual sales: \n", shifted_sales - sales)
print("Difference between shifted sales (previous day) and actual sales greater than 2000: \n", sales[shifted_sales - sales > 2000])

print("Percentage change in sales compared to previous day: \n", (shifted_sales / sales - 1) * 100)
print("Percentage change in sales compared to previous day: \n", sales.pct_change())
print("Cumulative sum of sales: \n", sales.cumsum())
print("Cumulative product of sales: \n", sales.cumprod())
print("Cumulative maximum of sales: \n", sales.cummax())
print("Cumulative minimum of sales: \n", sales.cummin())
print("Rolling sum of sales with window 3: \n", sales.rolling(window=3).sum())
print("Rolling mean of sales with window 3: \n", sales.rolling(window=3).mean())