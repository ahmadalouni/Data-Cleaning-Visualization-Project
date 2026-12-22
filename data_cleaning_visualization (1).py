"""
Task 1: Data Cleaning & Visualization Project
Key features covered:
1) Handle missing values, outliers, and duplicates.
2) Use Pandas, Matplotlib, and Seaborn.
3) Create a visual dashboard and reports of key findings.

Dataset: synthetic retail transaction records created for this learning project.
Run:
    pip install -r requirements.txt
    python data_cleaning_visualization.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "raw_retail_sales_dataset.csv")

print("RAW DATA SHAPE:", df.shape)
print("\\nMISSING VALUES BEFORE CLEANING:\\n", df.isna().sum())
print("\\nDUPLICATE ROWS:", df.duplicated().sum())

# 1. Standardize data types and text labels.
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].astype("string").str.strip().str.title()

# 2. Remove exact duplicate records.
df = df.drop_duplicates().copy()

# 3. Convert numeric columns and remove impossible values.
for col in ["Quantity", "Unit_Price", "Discount", "Sales", "Profit"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df[(df["Quantity"] > 0) & (df["Unit_Price"] > 0)].copy()

# 4. Handle missing values: mode for categories, median for numeric columns.
for col in ["Region", "Category", "Product"]:
    mode = df[col].mode(dropna=True)
    if len(mode):
        df[col] = df[col].fillna(mode.iloc[0])
for col in ["Unit_Price", "Discount", "Quantity"]:
    df[col] = df[col].fillna(df[col].median())
df["Quantity"] = df["Quantity"].round().astype(int)

# 5. Recalculate sales and profit using a valid profit margin.
df["Sales"] = df["Unit_Price"] * df["Quantity"] * (1 - df["Discount"])
margin = df["Profit"] / df["Sales"]
valid_margin = margin[(margin > 0) & (margin < 1)]
df["Profit_Margin"] = margin.where((margin > 0) & (margin < 1), valid_margin.median())
df["Profit"] = df["Sales"] * df["Profit_Margin"]

# 6. Detect and cap outliers using the IQR method.
for col in ["Sales", "Profit"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower = max(0, q1 - 1.5 * iqr)
    upper = q3 + 1.5 * iqr
    outlier_count = ((df[col] < lower) | (df[col] > upper)).sum()
    print(f"{col} outliers detected:", outlier_count)
    df[col] = df[col].clip(lower=lower, upper=upper)

df["Profit_Margin"] = (df["Profit"] / df["Sales"]).fillna(0)
df = df.sort_values("Order_Date").reset_index(drop=True)
df.to_csv(HERE / "cleaned_retail_sales_dataset.csv", index=False)

print("\\nMISSING VALUES AFTER CLEANING:\\n", df.isna().sum())
print("\\nCLEANED DATA SHAPE:", df.shape)

# 7. Summaries with Pandas.
category_summary = df.groupby("Category", as_index=False).agg(
    Total_Sales=("Sales", "sum"), Total_Profit=("Profit", "sum"), Orders=("Order_ID", "count")
)
region_summary = df.groupby("Region", as_index=False).agg(
    Total_Sales=("Sales", "sum"), Total_Profit=("Profit", "sum"), Orders=("Order_ID", "count")
)
category_summary.to_csv(HERE / "category_summary.csv", index=False)
region_summary.to_csv(HERE / "region_summary.csv", index=False)

# 8. Visual reports with Matplotlib and Seaborn.
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 9))
sns.barplot(data=category_summary.sort_values("Total_Sales", ascending=False),
            x="Category", y="Total_Sales", ax=axes[0, 0], color="#4C78A8")
axes[0, 0].set_title("Sales by Category")
sns.barplot(data=region_summary.sort_values("Total_Sales", ascending=False),
            x="Region", y="Total_Sales", ax=axes[0, 1], color="#59A14F")
axes[0, 1].set_title("Sales by Region")
monthly = df.assign(Month=df["Order_Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False)["Sales"].sum()
sns.lineplot(data=monthly, x="Month", y="Sales", marker="o", ax=axes[1, 0], color="#F28E2B")
axes[1, 0].set_title("Monthly Sales Trend")
axes[1, 0].tick_params(axis="x", rotation=45)
sns.scatterplot(data=df, x="Sales", y="Profit", hue="Category", alpha=.65, ax=axes[1, 1])
axes[1, 1].set_title("Sales vs Profit")
fig.suptitle("Retail Sales Analysis Dashboard", fontsize=17, weight="bold")
fig.tight_layout()
fig.savefig(HERE / "sales_analysis_dashboard.png", dpi=180, bbox_inches="tight")
plt.show()

print("\\nDashboard saved as sales_analysis_dashboard.png")
