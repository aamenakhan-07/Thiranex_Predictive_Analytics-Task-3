
import pandas as pd
import random

# Reproducible dataset
random.seed(42)

# Monthly sales data: January 2023 to December 2025
dates = pd.date_range(
    start="2023-01-01",
    end="2025-12-01",
    freq="MS"
)

seasonal_factors = {
    1: 0.90,
    2: 0.85,
    3: 1.00,
    4: 0.95,
    5: 1.05,
    6: 1.00,
    7: 0.95,
    8: 1.05,
    9: 1.10,
    10: 1.15,
    11: 1.25,
    12: 1.35
}

records = []

for i, date in enumerate(dates):

    # Growing business trend
    base_revenue = 300000 + (i * 9000)

    # Seasonal effect
    seasonal_effect = seasonal_factors[date.month]

    # Random variation
    variation = random.uniform(0.94, 1.06)

    revenue = round(
        base_revenue * seasonal_effect * variation,
        2
    )

    average_order_value = random.uniform(3500, 5000)

    orders = round(revenue / average_order_value)

    units_sold = orders * random.randint(2, 5)

    marketing_spend = round(
        revenue * random.uniform(0.04, 0.09),
        2
    )

    records.append({
        "Date": date.strftime("%Y-%m-%d"),
        "Year": date.year,
        "Month": date.strftime("%B"),
        "Revenue": revenue,
        "Orders": orders,
        "Units_Sold": units_sold,
        "Marketing_Spend": marketing_spend
    })

# Create DataFrame
df = pd.DataFrame(records)

# Save dataset
df.to_csv("historical_sales_data.csv", index=False)

print("=" * 45)
print("HISTORICAL SALES DATASET CREATED")
print("=" * 45)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Date Range:", df["Date"].min(), "to", df["Date"].max())

print("\nTotal Revenue: ₹", round(df["Revenue"].sum(), 2))
print("Total Orders:", df["Orders"].sum())
print("Total Units Sold:", df["Units_Sold"].sum())

print("\nFile saved: historical_sales_data.csv")
print("=" * 45)
