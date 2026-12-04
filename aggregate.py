# self- assessment questions
#1. My charts clearly show the main findings through their titles and labels. I would make sure the labels are easy to read so anyone can understand them quickly.
#2. The South generated $605,454.95, about 28.6% above the average region revenue. December generated $199,684.11, about 26.5% above the average monthly revenue. Electronics generated $622,376.87, about 98.1% above the average category revenue.
#3. The hardest part was grouping the data and creating charts using Python. I learned how to organize data and show important findings, which will help me with the capstone.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# EXERCISE 1

region_revenue = df.groupby("region")["revenue"].sum().reset_index()

region_revenue = region_revenue.sort_values("revenue", ascending=False)

fig, ax = plt.subplots()

ax.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")

ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue ($)")

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# ==========================================
# EXERCISE 2
# ==========================================

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

fig, ax = plt.subplots()

ax.plot(monthly_revenue.index, monthly_revenue.values, marker="o")

ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Total Revenue ($)")
ax.set_xticks(range(1, 13))

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# ==========================================
# EXERCISE 3
# ==========================================

fig, ax = plt.subplots()

ax.hist(df["revenue"], bins=20, edgecolor="black")

ax.set_title("Order Revenue Distribution")
ax.set_xlabel("Order Revenue ($)")
ax.set_ylabel("Number of Orders")

plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

# The distribution is right-skewed because a few large orders increase the mean. The median is better for showing a typical order's revenue.

# ==========================================
# EXERCISE 4
# ==========================================

category_revenue = df.groupby("product_category")["revenue"].sum()

# A bar chart is useful because it compares revenue across categories.
fig, ax = plt.subplots()

category_revenue.plot(kind="bar", ax=ax, color="teal")

ax.set_title("Revenue by Product Category")
ax.set_xlabel("Product Category")
ax.set_ylabel("Total Revenue ($)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# EXERCISE 5

plt.figure(figsize=(8, 5))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Seaborn makes the chart look cleaner and requires less code.

# EXERCISE 6

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary)

# South has the most orders with 1,465.
# North has the highest average order value at $454.00.