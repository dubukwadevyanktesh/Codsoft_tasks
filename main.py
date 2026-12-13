"""
Task 3: Data Visualization
Run: python main.py
Creates five chart PNGs and a short insights.txt file in charts/.
Dataset: synthetic educational demo data included with this project.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset" / "superstore_demo.csv"
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", palette="deep")

df = pd.read_csv(DATA, parse_dates=["Order Date"])
required = ["Order Date", "Region", "Category", "Sales", "Profit", "Quantity"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Dataset missing required columns: {missing}")

# 1. Bar chart: sales by category
fig, ax = plt.subplots(figsize=(8, 5))
df.groupby("Category")["Sales"].sum().sort_values().plot(kind="bar", ax=ax)
ax.set(title="Total Sales by Category", xlabel="Category", ylabel="Sales")
plt.xticks(rotation=20, ha="right"); plt.tight_layout()
fig.savefig(OUT/"bar_chart.png", dpi=160); plt.close(fig)

# 2. Line chart: monthly sales trend
monthly = df.set_index("Order Date").resample("MS")["Sales"].sum()
fig, ax = plt.subplots(figsize=(9, 5))
monthly.plot(ax=ax, marker="o", linewidth=2)
ax.set(title="Monthly Sales Trend", xlabel="Month", ylabel="Sales")
plt.tight_layout(); fig.savefig(OUT/"line_chart.png", dpi=160); plt.close(fig)

# 3. Pie chart: sales share by region
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%", startangle=90)
ax.set_title("Sales Share by Region")
plt.tight_layout(); fig.savefig(OUT/"pie_chart.png", dpi=160); plt.close(fig)

# 4. Histogram: order sales distribution
fig, ax = plt.subplots(figsize=(8, 5))
sns.histplot(df["Sales"], bins=30, kde=True, ax=ax)
ax.set(title="Distribution of Order-Line Sales", xlabel="Sales", ylabel="Frequency")
plt.tight_layout(); fig.savefig(OUT/"histogram.png", dpi=160); plt.close(fig)

# 5. Scatter plot: sales vs profit
fig, ax = plt.subplots(figsize=(8, 5))
sns.scatterplot(data=df, x="Sales", y="Profit", hue="Category", alpha=.65, ax=ax)
ax.set(title="Sales vs Profit", xlabel="Sales", ylabel="Profit")
ax.legend(title="Category", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout(); fig.savefig(OUT/"scatter_plot.png", dpi=160); plt.close(fig)

best_cat = df.groupby("Category")["Sales"].sum().idxmax()
best_region = df.groupby("Region")["Profit"].sum().idxmax()
monthly_total = df.set_index("Order Date").resample("MS")["Sales"].sum()
peak_month = monthly_total.idxmax().strftime("%B %Y")
insights = [
    f"Highest sales category: {best_cat}.",
    f"Highest total profit region: {best_region}.",
    f"Peak monthly sales: {peak_month}.",
    f"Total sales: {df['Sales'].sum():,.2f}.",
    f"Total profit: {df['Profit'].sum():,.2f}.",
    "Note: These results are calculated from the included synthetic demonstration dataset."
]
(OUT/"insights.txt").write_text("\\n".join(insights), encoding="utf-8")
print("Done. Five charts and insights saved in the charts/ folder.")
