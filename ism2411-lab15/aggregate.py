import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

# ===== Q1: Revenue by region =====
q1 = df.groupby("region")["revenue"].sum().reset_index()
q1 = q1.sort_values("revenue", ascending=False)
print(q1)

plt.figure(figsize=(8, 5))
sns.barplot(data=q1, x="region", y="revenue", color="steelblue")
# Seaborn: takes the DataFrame and column names directly, so it's less code, and the default style looks cleaner.
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Q1 finding: South is the top region with $605,454.95 in total revenue.

# ===== Q2: Monthly revenue trend =====
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

q2 = df.groupby("month")["revenue"].sum().reset_index()
print(q2)

avg = q2["revenue"].mean()
peak = q2.loc[q2["revenue"].idxmax()]
pct_above = (peak["revenue"] - avg) / avg * 100
print(f"Peak month: {int(peak['month'])}, ${peak['revenue']:,.2f}, {pct_above:.1f}% above average")

plt.figure(figsize=(9, 5))
plt.plot(q2["month"], q2["revenue"], marker="o", color="darkorange")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

# Q2 finding: December (month 12) was the peak month with $199,684.11 in revenue, 26.5% above the monthly average.

# ===== Q3: Order size distribution =====
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="seagreen", edgecolor="white")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median order size:", round(df["revenue"].median(), 2))
print("Mean order size:", round(df["revenue"].mean(), 2))

# Q3 finding: The distribution is right-skewed (mean $409.32 vs median $144.99), so a few large orders pull the mean up. An analyst should use the median to describe a typical order.

# ===== Q4 (custom): Which product category generates the most revenue? =====
# Chart choice: a horizontal bar chart, because we're comparing totals across categories,
# and sorted horizontal bars make the ranking and the category names easy to read.
q4 = df.groupby("product_category")["revenue"].sum().sort_values()
print(q4)

plt.figure(figsize=(9, 5))
plt.barh(q4.index, q4.values, color="mediumpurple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Q4 finding: Electronics is the top category with $622,376.87 in revenue, about 5x more than Paper ($123,157.69).

# ===== Q6: Total revenue and order count per region =====
q6 = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
)
q6["avg_order_value"] = q6["total_revenue"] / q6["order_count"]
print(q6)

# Q6 answer: South has the most orders (1,465). North has the highest average order value (~$454.00 per order).

# ===== Reflection =====
# 1. No, I don't think someone could state the key finding in 10 seconds. The titles only
#    describe the chart ("Total Revenue by Region") instead of the finding. Better titles would
#    state the takeaway, like "South Leads All Regions in Revenue" or "Revenue Peaks in December".
#
# 2. Q1: The South region drove $605,454.95 in revenue, about 29% above the regional average.
#    Q2: December drove $199,684.11 in revenue, 26.5% above the monthly average.
#    Q3: The median order is $144.99, while the mean is $409.32, 182% higher, because a few large orders skew it right.
#
# 3. The hardest parts were the setup at the start, installing seaborn, and going back to change
#    lines in the middle of the code (swapping plt.bar for sns.barplot). For the capstone I'll set
#    up and install packages first, and plan my charts before I start coding.