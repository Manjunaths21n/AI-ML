"""A first tour of Pandas DataFrame fundamentals.

Install once with: python -m pip install pandas
Run this file with: python Pandas-dataframe-Fundamental.py
Read each section, change the examples, and run it again to experiment.

A DataFrame is a two-dimensional, labeled table: rows (index) x columns.
Each column is a Series, so everything you learned about Series applies here.
"""

import numpy as np
import pandas as pd


def section(title):
    print(f"\n=== {title} ===")


def main():
    # 1. Creating a DataFrame
    section("1. Creating a DataFrame")
    data = {
        "name": ["Asha", "Ravi", "Meera", "John", "Sara", "Kiran"],
        "city": ["Pune", "Delhi", "Pune", "Mumbai", "Delhi", "Pune"],
        "age": [23, 31, 27, 35, 29, 24],
        "salary": [52000, 78000, 61000, 90000, 70000, np.nan],
    }
    df = pd.DataFrame(data)  # dict keys become column names
    print(df)

    rows = [{"product": "pen", "price": 10}, {"product": "book", "price": 120}]
    print("From a list of dicts (one dict per row):\n", pd.DataFrame(rows))
    # Real projects usually load files instead: pd.read_csv("file.csv")

    # 2. Inspecting the table
    section("2. Inspecting")
    print("head(3):\n", df.head(3))          # first rows (tail() shows the last)
    print("shape (rows, columns):", df.shape)
    print("columns:", list(df.columns))
    print("dtypes:\n", df.dtypes)
    print("info():")
    df.info()                               # columns, non-null counts, dtypes
    print("describe() (numeric columns):\n", df.describe().round(1))

    # 3. Selecting columns
    section("3. Selecting columns")
    print("df['name'] -> a Series:\n", df["name"])
    print("df[['name', 'age']] -> a DataFrame:\n", df[["name", "age"]])

    # 4. Selecting rows and cells: loc (labels) vs iloc (positions)
    section("4. loc vs iloc")
    print("df.loc[0] (row with index label 0):\n", df.loc[0])
    print("df.iloc[-1] (last row by position):\n", df.iloc[-1])
    print("df.loc[1:3, ['name', 'city']] (end INCLUDED):\n",
          df.loc[1:3, ["name", "city"]])
    print("df.iloc[1:3, 0:2] (end EXCLUDED):\n", df.iloc[1:3, 0:2])
    print("Single cell df.loc[2, 'salary']:", df.loc[2, "salary"])

    # 5. Filtering rows with conditions
    section("5. Filtering rows")
    print("Age over 28:\n", df[df["age"] > 28])
    # Combine conditions with & (and), | (or), ~ (not); wrap each in parentheses.
    print("From Pune AND age under 26:\n", df[(df["city"] == "Pune") & (df["age"] < 26)])
    print("City is Delhi or Mumbai (isin):\n", df[df["city"].isin(["Delhi", "Mumbai"])])
    print("query() reads like a sentence:\n", df.query("age >= 27 and city == 'Delhi'"))

    # 6. Adding, changing, and removing columns
    section("6. Changing columns")
    df["bonus"] = df["salary"] * 0.10                    # vectorized, no loop
    df["level"] = np.where(df["age"] >= 30, "senior", "junior")
    df = df.rename(columns={"salary": "annual_salary"})
    print(df)
    print("Without the bonus column (drop returns a new DataFrame):\n",
          df.drop(columns=["bonus"]))
    df.loc[df["name"] == "Asha", "city"] = "Bengaluru"   # update matching cells
    print("Asha moved:", df.loc[df["name"] == "Asha", "city"].iloc[0])

    # 7. Sorting
    section("7. Sorting")
    print("By age (oldest first):\n", df.sort_values("age", ascending=False))
    print("By city, then salary:\n",
          df.sort_values(["city", "annual_salary"])[["name", "city", "annual_salary"]])

    # 8. Missing data
    section("8. Missing data")
    print("Missing values per column:\n", df.isna().sum())
    print("dropna() removes rows with any NaN:\n", df.dropna())
    median_salary = df["annual_salary"].median()
    df["annual_salary"] = df["annual_salary"].fillna(median_salary)
    df["bonus"] = df["annual_salary"] * 0.10
    print(f"After filling salary with the median ({median_salary}):\n", df)

    # 9. Group by: split -> apply -> combine
    section("9. Group by")
    print("Average salary per city:\n", df.groupby("city")["annual_salary"].mean())
    print("Several stats per city:\n",
          df.groupby("city").agg(people=("name", "count"),
                                 avg_age=("age", "mean"),
                                 max_salary=("annual_salary", "max")))
    print("value_counts of level:\n", df["level"].value_counts())

    # 10. Applying functions
    section("10. Applying functions")
    df["name_upper"] = df["name"].str.upper()             # string methods via .str
    df["age_group"] = df["age"].map(lambda a: "20s" if a < 30 else "30s")
    print(df[["name", "name_upper", "age", "age_group"]])

    # 11. Combining DataFrames
    section("11. Combining DataFrames")
    city_info = pd.DataFrame({"city": ["Pune", "Delhi", "Mumbai"],
                              "state": ["Maharashtra", "Delhi", "Maharashtra"]})
    merged = df.merge(city_info, on="city", how="left")   # like a SQL LEFT JOIN
    print("merge on 'city' (Bengaluru has no match -> NaN):\n",
          merged[["name", "city", "state"]])
    new_people = pd.DataFrame({"name": ["Leo"], "city": ["Delhi"], "age": [40]})
    print("concat (stack rows):\n",
          pd.concat([df[["name", "city", "age"]], new_people], ignore_index=True))

    # 12. Reshaping with pivot_table
    section("12. Pivot table")
    print(df.pivot_table(values="annual_salary", index="city",
                         columns="level", aggfunc="mean"))

    # 13. Saving and loading (CSV is the most common format)
    section("13. CSV round trip")
    csv_text = df[["name", "city", "age"]].to_csv(index=False, lineterminator="\n")
    print("to_csv output:\n", csv_text)
    # df.to_csv("people.csv", index=False)   # write to a file
    # pd.read_csv("people.csv")              # read it back


if __name__ == "__main__":
    main()


# Practice ideas:
# 1. Build a DataFrame of 5 products with columns: name, category, price, quantity.
products = pd.DataFrame({
    "name": ["Product A", "Product B", "Product C", "Product D", "Product E"],
    "category": ["Electronics", "Electronics", "Clothing", "Clothing", "Food"],
    "price": [120, 80, 50, 60, 30],
    "quantity": [10, 5, 20, 15, 50]
})
print(products);
# 2. Add a "total" column = price * quantity, then sort by total (highest first).
products['total'] = products['price'] * products['quantity'];
print(products);

# 3. Filter products with price > 100 in a category of your choice.
print('Filter products with price > 100 in a category of your choice:', products[products['price']>100])

# 4. Use groupby("category") to find the total quantity sold per category.
print('Use groupby("category") to find the total quantity sold per category.')
print('=>', products.groupby('category')['quantity'].sum())

# 5. Set one price to np.nan, count missing values, and fill it with the mean price.
print(' Set one price to np.nan, count missing values, and fill it with the mean price.')
products.loc[0, 'price'] = np.nan
print(products);
print('Count of missing prices:', products['price'].isna().sum())
products['price'] = products['price'].fillna(products['price'].mean())
print('Products after filling missing price with mean:\n', products)
