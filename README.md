# Sales Data Analysis

Analysis of one year of (synthetic) sales data with Python and Pandas:
product ranking, monthly trends, and seasonality.

![Monthly Sales Trend](monthly_trend.png)

## Key findings

- **Cable Set** is the top seller (73,341 units/year — almost 2x Sensor A)
- Sales show strong **seasonality**: peak in March, low in September (ratio ~1.8:1)
- Two products carry most of the volume (classic ABC structure)

## Project structure

| File | Purpose |
|---|---|
| `generate_data.py` | Creates the synthetic dataset (365 days x 4 products, seeded) |
| `sales_data.csv` | Generated dataset (1,460 rows) |
| `analysis.py` | Product ranking, monthly trend, chart export |

## How to run

```bash
pip install pandas matplotlib
python generate_data.py
python analysis.py
```

## Tech stack

Python 3.13 · Pandas · NumPy · matplotlib
