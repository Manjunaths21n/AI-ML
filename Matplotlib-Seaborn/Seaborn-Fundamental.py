"""A first tour of Seaborn fundamentals.

Install once with: python -m pip install seaborn pandas matplotlib numpy
Run this file with: python Seaborn-Fundamental.py
Seaborn is built on top of Matplotlib: it works directly with Pandas
DataFrames and makes statistical charts with very little code.
Every chart is saved as a PNG in a "plots" folder next to this file,
and all windows are shown together at the end (close them to finish).
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

PLOTS_DIR = Path(__file__).parent / "plots"


def section(title):
    print(f"\n=== {title} ===")


def save(fig, name):
    path = PLOTS_DIR / f"sns_{name}.png"
    fig.savefig(path, dpi=100, bbox_inches="tight")
    print("Saved:", path.name)


def make_orders():
    """Small, made-up shop orders table (built locally, no internet needed)."""
    rng = np.random.default_rng(7)
    n = 120
    df = pd.DataFrame({
        "day": rng.choice(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], n),
        "channel": rng.choice(["Online", "Store"], n, p=[0.6, 0.4]),
        "items": rng.integers(1, 8, n),
    })
    # Bill depends on items so there is a real relationship to discover
    df["bill"] = (df["items"] * rng.normal(12, 3, n)).round(2)
    df["tip"] = (df["bill"] * rng.uniform(0.05, 0.2, n)).round(2)
    return df


def main():
    PLOTS_DIR.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")   # one line for a clean, consistent look

    orders = make_orders()
    day_order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    print("Orders data (first rows):")
    print(orders.head())

    # 1. The Seaborn pattern: data=DataFrame, x=/y=/hue= column names
    section("1. The basic pattern")
    print("sns.<plot>(data=df, x='col', y='col', hue='col')")
    print("hue splits the data by a category and colors each group")

    # 2. Univariate: distribution of one variable
    section("2. Univariate - histplot / kdeplot")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    sns.histplot(data=orders, x="bill", bins=15, kde=True, ax=ax1)  # kde = smooth curve
    ax1.set_title("Histogram + KDE of bill")
    sns.kdeplot(data=orders, x="bill", hue="channel", fill=True, ax=ax2)
    ax2.set_title("KDE by channel")
    print("Bill summary:\n", orders["bill"].describe().round(2))
    save(fig, "02_univariate")

    # 3. Categorical counts: countplot (how many rows per category)
    section("3. Categorical - countplot")
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.countplot(data=orders, x="day", hue="channel", order=day_order, ax=ax)
    ax.set_title("Number of orders per day")
    print("Orders per channel:\n", orders["channel"].value_counts())
    save(fig, "03_countplot")

    # 4. Categorical vs numeric: barplot shows the MEAN with a confidence interval
    section("4. Categorical - barplot / boxplot / violinplot")
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    sns.barplot(data=orders, x="channel", y="bill", ax=axes[0])
    axes[0].set_title("Mean bill (bar = average)")
    sns.boxplot(data=orders, x="channel", y="bill", ax=axes[1])
    axes[1].set_title("Bill spread (box)")
    sns.violinplot(data=orders, x="channel", y="bill", ax=axes[2])
    axes[2].set_title("Bill shape (violin)")
    print("Mean bill per channel:\n", orders.groupby("channel")["bill"].mean().round(2))
    save(fig, "04_categorical")

    # 5. Bivariate: relationship between two numeric variables
    section("5. Bivariate - scatterplot / regplot")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    sns.scatterplot(data=orders, x="bill", y="tip", hue="channel", size="items", ax=ax1)
    ax1.set_title("Tip vs bill")
    sns.regplot(data=orders, x="items", y="bill", ax=ax2)   # adds a best-fit line
    ax2.set_title("Bill grows with items")
    print("Correlation items vs bill:", round(orders["items"].corr(orders["bill"]), 3))
    save(fig, "05_bivariate")

    # 6. Time series: lineplot (aggregates repeated x values to the mean + band)
    section("6. Time series - lineplot")
    dates = pd.date_range("2026-01-01", periods=30, freq="D")
    rng = np.random.default_rng(1)
    daily = pd.DataFrame({
        "date": dates,
        "sales": 100 + np.arange(30) * 2 + rng.normal(0, 8, 30),  # upward trend + noise
    })
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=daily, x="date", y="sales", marker="o", ax=ax)
    ax.set_title("Daily sales in January")
    fig.autofmt_xdate()   # tilts dates so they don't overlap
    print("First vs last day sales:", round(daily["sales"].iloc[0], 1), "->",
          round(daily["sales"].iloc[-1], 1))
    save(fig, "06_lineplot")

    # 7. Multivariate: heatmap of the correlation matrix
    section("7. Multivariate - heatmap")
    corr = orders[["items", "bill", "tip"]].corr()
    print("Correlation matrix:\n", corr.round(2))
    fig, ax = plt.subplots()
    sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Correlation heatmap")
    save(fig, "07_heatmap")

    # 8. Multivariate: pairplot = scatter for every pair + distribution on the diagonal
    section("8. Multivariate - pairplot")
    # Figure-level functions (pairplot, relplot, catplot, displot) build their own
    # figure, so they return a grid object instead of taking ax=
    grid = sns.pairplot(orders, vars=["items", "bill", "tip"], hue="channel")
    print("pairplot returns:", type(grid).__name__)
    save(grid.figure, "08_pairplot")

    # 9. Figure-level facets: one subplot per category with col=
    section("9. Facets - relplot / catplot")
    grid = sns.relplot(data=orders, x="bill", y="tip", col="channel", height=3.5)
    grid.set_titles("{col_name} orders")
    save(grid.figure, "09_relplot_facets")
    grid = sns.catplot(data=orders, x="day", y="bill", kind="box",
                       order=day_order, height=3.5, aspect=2)
    save(grid.figure, "09_catplot_box")

    print(f"\nAll charts saved in: {PLOTS_DIR}")
    plt.show()   # opens every figure; the script ends when you close them


if __name__ == "__main__":
    main()

# Practice ideas:
# 1. Add a "weekend" column (Sat/Sun = True) and use it as hue in a boxplot of bill.
# 2. Plot a histplot of tip with bins=10 and then bins=30; what changes?
# 3. Use sns.barplot with estimator="sum" to show total bill per day.
# 4. Make a heatmap of the mean bill per day (rows) and channel (columns) using pivot_table.
# 5. Try sns.set_theme(style="darkgrid") and re-run; compare the look of your charts.
