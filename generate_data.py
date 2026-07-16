import pandas as pd
import numpy as np

np.random.seed(42)  # same random data every run (reproducibility)

dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
products = ["Sensor A", "Sensor B", "Controller X", "Cable Set"]

rows = []
for date in dates:
    for product in products:
        base = {"Sensor A": 120, "Sensor B": 80,
                "Controller X": 45, "Cable Set": 200}[product]
        season = 1 + 0.3 * np.sin(2 * np.pi * date.dayofyear / 365)
        noise = np.random.normal(1.0, 0.15)
        units = max(0, int(base * season * noise))
        rows.append({"date": date, "product": product, "units_sold": units})

df = pd.DataFrame(rows)
df.to_csv("sales_data.csv", index=False)
print(f"Created sales_data.csv with {len(df)} rows")
print(df.head())