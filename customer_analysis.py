"""
Customer Sales Analysis
Uses pandas for all data manipulation, produces charts in charts/ and
a summary in outputs/summary.txt.

Run:  python customer_analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).parent
DATA = BASE / "data"
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")

# ---------------------------------------------------------------
# Day 1: Load and explore
# ---------------------------------------------------------------
sales = pd.read_csv(DATA / "sales_data.csv", parse_dates=["Date"])
churn = pd.read_csv(DATA / "customer_data.csv")

print("Sales shape:", sales.shape)
print("Churn shape:", churn.shape)
print("\nMissing values (sales):\n", sales.isna().sum())
print("\nMissing values (churn):\n", churn.isna().sum())

# Sanity check: does Total_Sales equal Quantity * Price?
mismatch = (sales["Quantity"] * sales["Price"] != sales["Total_Sales"]).sum()
print(f"\nRows where Total_Sales != Quantity*Price: {mismatch}")

# ---------------------------------------------------------------
# Day 2: Cleaning and feature creation
# ---------------------------------------------------------------
sales = sales.drop_duplicates()
sales["Month"] = sales["Date"].dt.to_period("M").astype(str)
sales["Day_of_Week"] = sales["Date"].dt.day_name()
sales["Unit_Price_Band"] = pd.cut(
    sales["Price"], bins=[0, 15000, 30000, 50000],
    labels=["Low", "Mid", "High"]
)

churn["Total_Charges_Check"] = churn["Tenure"] * churn["MonthlyCharges"]
churn["Lifetime_Value_Est"] = churn["MonthlyCharges"] * churn["Tenure"]

# ---------------------------------------------------------------
# Day 3: Customer analysis (sales side)
# ---------------------------------------------------------------
customer_summary = (
    sales.groupby("Customer_ID")
    .agg(Orders=("Total_Sales", "size"),
         Revenue=("Total_Sales", "sum"),
         Avg_Order=("Total_Sales", "mean"))
    .sort_values("Revenue", ascending=False)
)
top10 = customer_summary.head(10)
print("\nTop 10 customers by revenue:\n", top10)

region_summary = sales.groupby("Region")["Total_Sales"].agg(["count", "sum", "mean"])
print("\nRegion summary:\n", region_summary)

# ---------------------------------------------------------------
# Day 4: Sales patterns
# ---------------------------------------------------------------
product_summary = (
    sales.groupby("Product")
    .agg(Units=("Quantity", "sum"), Revenue=("Total_Sales", "sum"))
    .sort_values("Revenue", ascending=False)
)
monthly = sales.groupby("Month")["Total_Sales"].sum()
print("\nProduct summary:\n", product_summary)
print("\nMonthly revenue:\n", monthly)

# ---------------------------------------------------------------
# Day 5: Advanced analysis (pivot tables, merging attempt)
# ---------------------------------------------------------------
pivot = sales.pivot_table(
    index="Region", columns="Product",
    values="Total_Sales", aggfunc="sum", fill_value=0
)
print("\nRevenue pivot (Region x Product):\n", pivot)

# Attempted merge: the two files share no customer key.
merged = sales.merge(churn, left_on="Customer_ID", right_on="CustomerID", how="left")
matched = merged["CustomerID"].notna().sum()
print(f"\nSales rows matched to churn file: {matched} of {len(sales)}")

# Churn analysis, which does not need the sales file
churn_by_contract = churn.groupby("Contract")["Churn"].agg(["count", "mean"])
churn_by_payment = churn.groupby("PaymentMethod")["Churn"].agg(["count", "mean"])
print("\nChurn rate by contract:\n", churn_by_contract)
print("\nChurn rate by payment method:\n", churn_by_payment)

# ---------------------------------------------------------------
# Day 6: Visualizations
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5))
monthly.plot(kind="bar", ax=ax, color="#2E86AB")
ax.set_title("Monthly Revenue")
ax.set_ylabel("Revenue")
plt.tight_layout(); plt.savefig(CHARTS / "01_monthly_revenue.png", dpi=120); plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
region_summary["sum"].sort_values().plot(kind="barh", ax=ax, color="#F18F01")
ax.set_title("Revenue by Region")
plt.tight_layout(); plt.savefig(CHARTS / "02_region_revenue.png", dpi=120); plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
product_summary["Revenue"].plot(kind="pie", ax=ax, autopct="%1.0f%%", ylabel="")
ax.set_title("Revenue Share by Product")
plt.tight_layout(); plt.savefig(CHARTS / "03_product_share.png", dpi=120); plt.close()

fig, ax = plt.subplots(figsize=(9, 6))
sns.heatmap(pivot, annot=True, fmt=",.0f", cmap="YlGnBu", ax=ax)
ax.set_title("Revenue Heatmap: Region x Product")
plt.tight_layout(); plt.savefig(CHARTS / "04_region_product_heatmap.png", dpi=120); plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
churn_by_contract["mean"].mul(100).plot(kind="bar", ax=ax, color="#C73E1D")
ax.set_title("Churn Rate by Contract Type (%)")
ax.set_ylabel("Churn %")
plt.xticks(rotation=0)
plt.tight_layout(); plt.savefig(CHARTS / "05_churn_by_contract.png", dpi=120); plt.close()

# ---------------------------------------------------------------
# Day 7: Summary for the report
# ---------------------------------------------------------------
summary_lines = [
    "CUSTOMER SALES ANALYSIS SUMMARY",
    f"Total revenue: {sales['Total_Sales'].sum():,.0f}",
    f"Unique customers (sales): {sales['Customer_ID'].nunique()}",
    f"Average order value: {sales['Total_Sales'].mean():,.0f}",
    f"Date range: {sales['Date'].min().date()} to {sales['Date'].max().date()}",
    f"Top customer: {top10.index[0]} with {top10['Revenue'].iloc[0]:,.0f}",
    f"Top region: {region_summary['sum'].idxmax()}",
    f"Top product: {product_summary['Revenue'].idxmax()}",
    f"Sales rows matched to churn file: {matched} of {len(sales)}",
    f"Overall churn rate (churn file): {churn['Churn'].mean():.1%}",
]
(BASE / "summary.txt").write_text("\n".join(summary_lines), encoding="utf-8")
print("\n" + "\n".join(summary_lines))
