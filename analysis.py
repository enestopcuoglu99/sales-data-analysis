import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv", parse_dates=["date"])

# --- Question 1: Which product sells the most? ---
by_product = df.groupby("product")["units_sold"].sum().sort_values(ascending=False)
print("--- Total units by product ---")
print(by_product)

# --- Question 2: Monthly sales trend ---
df["month"] = df["date"].dt.month
monthly = df.groupby("month")["units_sold"].sum()
print()
print("--- Monthly totals ---")
print(monthly)

# --- Chart: trend line ---
monthly.plot(kind="line", marker="o", color="steelblue")
plt.title("Monthly Sales Trend 2025")
plt.xlabel("Month")
plt.ylabel("Units sold")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.show()