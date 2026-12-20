import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# 1. Create 12-month dataset
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

revenue = [50000, 55000, 52000, 60000, 65000, 70000,
           68000, 75000, 80000, 85000, 90000, 95000]

expenses = [30000, 32000, 31000, 35000, 38000, 40000,
            39000, 42000, 45000, 47000, 50000, 52000]

profit = np.array(revenue) - np.array(expenses)

ad_spend = [5000, 6000, 5500, 7000, 7500, 8000,
            8500, 9000, 9500, 10000, 11000, 12000]

# Category-wise sales
categories = ["Electronics", "Clothing", "Food",
              "Furniture", "Accessories"]

sales = [250000, 180000, 120000, 200000, 150000]

# Order value distribution
orders = np.random.randint(500, 10000, 100)

# 2. Create 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 3. Line Plot - Revenue vs Expenses
ax = axes[0, 0]

ax.plot(months, revenue, marker="o",
        color="blue", label="Revenue")

ax.plot(months, expenses, marker="s",
        color="red", label="Expenses")

ax.set_title("Monthly Revenue vs Expenses")
ax.set_xlabel("Months")
ax.set_ylabel("Amount (Rs.)")
ax.legend()
ax.grid(True, alpha=0.3)

# 4. Scatter Plot - Advertising vs Profit
ax = axes[0, 1]

ax.scatter(ad_spend, profit, color="green",
           s=80, label="Profit")

ax.set_title("Advertising Spend vs Profit")
ax.set_xlabel("Advertising Spend (Rs.)")
ax.set_ylabel("Profit (Rs.)")
ax.legend()
ax.grid(True, alpha=0.3)

# 5. Bar Chart - Category Sales
ax = axes[1, 0]

bars = ax.bar(categories, sales,
              color=["blue", "orange", "green",
                     "purple", "red"])

ax.bar_label(bars, fmt="%.0f")
ax.set_title("Category-wise Sales")
ax.set_xlabel("Product Categories")
ax.set_ylabel("Sales (Rs.)")
ax.tick_params(axis="x", rotation=20)
ax.legend([bars], ["Sales"])
ax.grid(axis="y", alpha=0.3)

# 6. Histogram - Order Value
ax = axes[1, 1]

ax.hist(orders, bins=10, color="skyblue",
        edgecolor="black", label="Orders")

ax.set_title("Order Value Distribution")
ax.set_xlabel("Order Value (Rs.)")
ax.set_ylabel("Frequency")
ax.legend()
ax.grid(axis="y", alpha=0.3)

# 7. Dashboard styling
fig.suptitle("EXECUTIVE BUSINESS ANALYTICS DASHBOARD",
             fontsize=17, fontweight="bold")

# Format currency axis
for ax in axes.flat:
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda x, pos: f"₹{x:,.0f}")
    )

# 8. Adjust layout and save
plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig("dashboard.png", dpi=300,
            bbox_inches="tight")

plt.show()

print("Dashboard saved successfully!")
