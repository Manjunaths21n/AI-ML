"""A first tour of Pandas Series fundamentals.

Install once with: python -m pip install pandas
Run this file with: python Panda-series-Fundamental.py
Read each section, change the examples, and run it again to experiment.

A Series is a one-dimensional, labeled array: values + an index (labels).
Think of it as a single column of a spreadsheet.
"""

import numpy as np
import pandas as pd


def section(title):
    print(f"\n=== {title} ===")


def main():
    # 1. Creating a Series
    section("1. Creating a Series")
    from_list = pd.Series([10, 20, 30])
    print("From a list (default index 0, 1, 2):\n", from_list)

    from_dict = pd.Series({"apple": 3, "banana": 5, "cherry": 7})
    print("From a dict (keys become the index):\n", from_dict)

    marks = pd.Series([78, 92, 65, 88, 95],
                      index=["Asha", "Ravi", "Meera", "John", "Sara"],
                      name="Marks")
    print("With a custom index and name:\n", marks)
    print("From a scalar:\n", pd.Series(0, index=["a", "b", "c"]))

    # 2. Attributes: describe the Series without changing it
    section("2. Attributes")
    print("values:", marks.values)          # underlying NumPy array
    print("index:", list(marks.index))
    print("dtype:", marks.dtype)            # data type of the values
    print("shape:", marks.shape, "| size:", marks.size, "| ndim:", marks.ndim)
    print("name:", marks.name)

    # 3. Selecting data: loc (by label) vs iloc (by position)
    section("3. loc vs iloc")
    print("marks.loc['Ravi']:", marks.loc["Ravi"])
    print("marks.iloc[1]:", marks.iloc[1])           # same element, by position
    print("marks.loc['Ravi':'John'] (end INCLUDED):\n", marks.loc["Ravi":"John"])
    print("marks.iloc[1:3] (end EXCLUDED):\n", marks.iloc[1:3])
    print("Several labels:\n", marks.loc[["Asha", "Sara"]])
    print("Reversed:\n", marks.iloc[::-1])

    # 4. Boolean filtering: keep values that meet a condition
    section("4. Boolean filtering")
    print("marks > 80:\n", marks > 80)
    print("Students above 80:\n", marks[marks > 80])
    # Use & (and), | (or), ~ (not) with parentheses; Python's and/or fail on a Series.
    print("Between 70 and 90:\n", marks[(marks >= 70) & (marks <= 90)])
    print("Not Asha or Ravi:\n", marks[~marks.index.isin(["Asha", "Ravi"])])

    # 5. Vectorized math: operations apply to every value, no loop needed
    section("5. Vectorized math")
    print("Add 5 grace marks:\n", marks + 5)
    print("As percentage of 120:\n", (marks / 120 * 100).round(1))
    print("Square root (NumPy works on a Series):\n", np.sqrt(marks).round(2))

    # 6. Index alignment: math matches LABELS, not positions
    section("6. Index alignment")
    week1 = pd.Series({"Mon": 10, "Tue": 20, "Wed": 30})
    week2 = pd.Series({"Tue": 1, "Wed": 2, "Thu": 3})
    print("week1 + week2 (missing labels -> NaN):\n", week1 + week2)
    print("week1.add(week2, fill_value=0):\n", week1.add(week2, fill_value=0))

    # 7. Statistics
    section("7. Statistics")
    print("sum:", marks.sum(), "| mean:", marks.mean(), "| median:", marks.median())
    print("min:", marks.min(), "| max:", marks.max(), "| std:", round(marks.std(), 2))
    print("Top scorer:", marks.idxmax(), "| Lowest scorer:", marks.idxmin())
    print("describe():\n", marks.describe())

    # 8. Sorting and ranking
    section("8. Sorting and ranking")
    print("sort_values (high to low):\n", marks.sort_values(ascending=False))
    print("sort_index (alphabetical names):\n", marks.sort_index())
    print("Top 3:\n", marks.nlargest(3))
    print("Rank (1 = highest):\n", marks.rank(ascending=False))

    # 9. Missing data: NaN means "no value"
    section("9. Missing data")
    temps = pd.Series([30.5, np.nan, 28.0, np.nan, 31.2],
                      index=["Mon", "Tue", "Wed", "Thu", "Fri"])
    print("temps:\n", temps)
    print("isna():\n", temps.isna())
    print("Count of missing:", temps.isna().sum())
    print("dropna():\n", temps.dropna())
    print("fillna(mean):\n", temps.fillna(temps.mean()).round(1))
    print("ffill() (copy previous value forward):\n", temps.ffill())

    # 10. Unique values and counts (great for categories)
    section("10. Unique values and counts")
    colors = pd.Series(["red", "blue", "red", "green", "blue", "red"])
    print("unique():", colors.unique())
    print("nunique():", colors.nunique())
    print("value_counts():\n", colors.value_counts())

    # 11. Transforming values
    section("11. Transforming values")
    print("map() with a function (pass/fail):\n",
          marks.map(lambda m: "pass" if m >= 70 else "fail"))
    print("replace(65, 70):\n", marks.replace(65, 70))
    print("astype(float):\n", marks.astype(float))
    print("String methods with .str:\n", colors.str.upper())

    # 12. Copies: pandas returns NEW objects; the original stays unchanged
    section("12. Copies and updating")
    bonus = marks.copy()
    bonus.loc["Meera"] = 70          # change one value by label
    print("Original Meera:", marks.loc["Meera"], "| Copy Meera:", bonus.loc["Meera"])
    sorted_marks = marks.sort_values()  # returns a new Series
    print("Sorted copy order:", list(sorted_marks.index))
    print("Original order unchanged:", list(marks.index))


if __name__ == "__main__":
    main()


# Practice ideas:
# 1. Create a Series of 7 daily temperatures indexed by weekday and print the hottest day.
daily_temperature = pd.Series([28, 23, 25, 22, 26, 25, 27], index=['Sun', 'Mon', 'Tus', 'Web', 'Thr', 'Fir', 'Sat'], name='Daily_Temperature')
# print('hottest day', daily_temperature.max())
hottest_day=daily_temperature.sort_values(ascending=False)
print('hottest day is: ', hottest_day.iloc[0:1])


# 2. Select only the weekend values using .loc with a list of labels.
print('weekend values: sun=', daily_temperature.loc['Sun'], ' Sat=', daily_temperature.loc['Sat'])
# 3. Put two NaN values in your Series, then fill them with the median.
print('Mwdian value before nan =',daily_temperature.median())
daily_temperature['Mon'] = np.nan
daily_temperature['Wed'] = np.nan
print('daily temperature with NAN: ', daily_temperature)
print('Median valud after nan =',daily_temperature.median())
print('daily temperature filled NAN with Median: ', daily_temperature.fillna(daily_temperature.median())) # fillna return new Series, original unchanged
# print('daily temperature filled NAN with Median: ', daily_temperature) # print original Series to show it is unchanged

# 4. Use map() to label each temperature "hot" (>= 30) or "pleasant".
print('Temperature labels:', daily_temperature.map(lambda t: 'hot' if t >= 30 else 'pleasant'))
# 5. Add two Series with different indexes and explain where NaN appears.
series_a = pd.Series([23,45,25],index=['Tue', 'Wed', 'Sat'])
series_b=pd.Series([22,42,29], index=['Sat','Sun','Mon'])
print('add two series: ', series_a.add(series_b))
