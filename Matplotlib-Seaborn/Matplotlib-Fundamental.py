"""A first tour of Matplotlib fundamentals.

Install once with: python -m pip install matplotlib numpy
Run this file with: python Matplotlib-Fundamental.py
Every chart is saved as a PNG in a "plots" folder next to this file,
and all windows are shown together at the end (close them to finish).
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PLOTS_DIR = Path(__file__).parent / "plots"


def section(title):
    print(f"\n=== {title} ===")


def save(fig, name):
    path = PLOTS_DIR / f"mpl_{name}.png"
    fig.savefig(path, dpi=100, bbox_inches="tight")
    print("Saved:", path.name)


def main():
    PLOTS_DIR.mkdir(exist_ok=True)

    # Small, concrete data used across the lesson
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    sales = [120, 135, 90, 150, 180, 220, 200]
    visitors = [300, 320, 250, 360, 400, 520, 480]

    # 1. Two ways to plot: pyplot style vs object-oriented (OO) style
    section("1. pyplot vs object-oriented style")
    # pyplot style: quick, works on the "current" figure
    plt.figure()
    plt.plot(days, sales)
    plt.title("pyplot style")
    save(plt.gcf(), "01_pyplot_style")
    # OO style: you hold the Figure (whole canvas) and Axes (one plot) explicitly.
    # Prefer this — it scales cleanly to multiple subplots.
    fig, ax = plt.subplots()
    ax.plot(days, sales)
    ax.set_title("Object-oriented style")
    print("Figure type:", type(fig).__name__, "| Axes type:", type(ax).__name__)
    save(fig, "01_oo_style")

    # 2. Line plot with labels, markers, legend and grid (good for trends / time series)
    section("2. Line plot")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(days, sales, marker="o", color="tab:blue", label="Sales")
    ax.plot(days, np.array(sales) * 0.8, linestyle="--", color="tab:gray", label="Target")
    ax.set_title("Weekly sales")
    ax.set_xlabel("Day")
    ax.set_ylabel("Units sold")
    ax.legend()             # uses the label= of each line
    ax.grid(alpha=0.3)      # alpha makes the grid faint
    print("Line plot: shows how a value changes in order (e.g. over time)")
    save(fig, "02_line")

    # 3. Bar chart (compare categories)
    section("3. Bar chart")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.bar(days, sales, color="tab:green")
    ax1.set_title("Vertical bar")
    ax2.barh(days, sales, color="tab:orange")   # barh is handy for long labels
    ax2.set_title("Horizontal bar")
    print("Bar chart: compares a number across categories")
    save(fig, "03_bar")

    # 4. Scatter plot (relationship between two numeric variables -> bivariate)
    section("4. Scatter plot")
    fig, ax = plt.subplots()
    # c= colors each point by a value, s= sets marker size
    points = ax.scatter(visitors, sales, c=sales, s=80, cmap="viridis")
    fig.colorbar(points, ax=ax, label="Sales")
    ax.set_xlabel("Visitors")
    ax.set_ylabel("Sales")
    ax.set_title("More visitors -> more sales?")
    print("Correlation visitors vs sales:", round(np.corrcoef(visitors, sales)[0, 1], 3))
    save(fig, "04_scatter")

    # 5. Histogram (distribution of a single variable -> univariate)
    section("5. Histogram")
    rng = np.random.default_rng(42)
    order_values = rng.normal(loc=50, scale=10, size=500)
    fig, ax = plt.subplots()
    ax.hist(order_values, bins=20, color="tab:purple", edgecolor="white")
    ax.axvline(order_values.mean(), color="red", linestyle="--", label="Mean")
    ax.set_title("Distribution of order values")
    ax.legend()
    print("Mean order value:", round(order_values.mean(), 2))
    print("bins controls how many bars the range is split into")
    save(fig, "05_histogram")

    # 6. Pie chart (parts of a whole; use sparingly, bars are usually clearer)
    section("6. Pie chart")
    channels = ["Online", "Store", "Phone"]
    share = [55, 35, 10]
    fig, ax = plt.subplots()
    ax.pie(share, labels=channels, autopct="%1.0f%%", startangle=90)
    ax.set_title("Sales by channel")
    print("autopct prints the percentage on each slice")
    save(fig, "06_pie")

    # 7. Box plot (spread, median and outliers; good for comparing groups)
    section("7. Box plot")
    store_a = rng.normal(100, 10, 50)
    store_b = rng.normal(120, 25, 50)
    fig, ax = plt.subplots()
    ax.boxplot([store_a, store_b], tick_labels=["Store A", "Store B"])
    ax.set_title("Daily sales spread")
    print("Box = middle 50% of data, line = median, dots = outliers")
    save(fig, "07_box")

    # 8. Subplots grid: several plots in one figure
    section("8. Subplots grid")
    fig, axes = plt.subplots(2, 2, figsize=(9, 6))
    print("axes shape:", axes.shape)   # a 2x2 NumPy array of Axes
    axes[0, 0].plot(days, sales)
    axes[0, 0].set_title("Line")
    axes[0, 1].bar(days, visitors)
    axes[0, 1].set_title("Bar")
    axes[1, 0].scatter(visitors, sales)
    axes[1, 0].set_title("Scatter")
    axes[1, 1].hist(order_values, bins=15)
    axes[1, 1].set_title("Histogram")
    fig.suptitle("Dashboard")
    fig.tight_layout()   # stops titles and labels from overlapping
    save(fig, "08_subplots")

    # 9. Styling and annotation
    section("9. Styles and annotations")
    print("Some available styles:", plt.style.available[:5])
    with plt.style.context("ggplot"):   # style applies only inside this block
        fig, ax = plt.subplots()
        ax.plot(days, sales, marker="o")
        best = int(np.argmax(sales))
        ax.annotate(
            "Best day",
            xy=(best, sales[best]),               # point to highlight
            xytext=(best - 2, sales[best] + 10),  # where the text goes
            arrowprops={"arrowstyle": "->"},
        )
        ax.set_ylim(0, 260)
        ax.set_title("Annotated with ggplot style")
        save(fig, "09_style_annotate")

    print(f"\nAll charts saved in: {PLOTS_DIR}")
    plt.show()   # opens every figure; the script ends when you close them


if __name__ == "__main__":
    main()

# Practice ideas:
# 1. Plot monthly temperatures for two cities on one line chart with a legend.
# 2. Make a horizontal bar chart of your 5 favourite fruits sorted by price.
# 3. Draw a histogram of 1000 random numbers and try bins=5, 20 and 50.
# 4. Build a 1x3 subplot figure: line, scatter and box plot of the same data.
# 5. Annotate the lowest point on the weekly sales line and save it as a PNG.
