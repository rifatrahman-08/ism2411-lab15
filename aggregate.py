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

# EXERCISE 2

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
