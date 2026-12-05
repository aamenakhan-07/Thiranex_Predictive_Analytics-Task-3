
import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

print("Starting visualization...", flush=True)

# Load prediction files
test_df = pd.read_csv("model_test_predictions.csv")
forecast_df = pd.read_csv("future_revenue_forecast.csv")

test_df["Date"] = pd.to_datetime(test_df["Date"])
forecast_df["Date"] = pd.to_datetime(forecast_df["Date"])

# CHART 1: ACTUAL VS PREDICTED

plt.figure(figsize=(10, 5))

plt.plot(
    test_df["Date"],
    test_df["Actual_Revenue"],
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    test_df["Date"],
    test_df["Predicted_Revenue"],
    marker="s",
    linestyle="--",
    label="Predicted Revenue"
)

plt.title("Actual vs Predicted Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("actual_vs_predicted.png", dpi=200)
plt.close()

print("Chart 1 saved!", flush=True)

# CHART 2: FUTURE FORECAST

plt.figure(figsize=(10, 5))

plt.plot(
    forecast_df["Date"],
    forecast_df["Predicted_Revenue"],
    marker="o",
    label="Forecasted Revenue"
)

plt.title("Future Monthly Revenue Forecast")
plt.xlabel("Month")
plt.ylabel("Predicted Revenue (Rs.)")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("future_revenue_forecast.png", dpi=200)
plt.close()

print("Chart 2 saved!", flush=True)

# CHART 3: PREDICTION ERROR

test_df["Prediction_Error"] = (
    test_df["Actual_Revenue"] -
    test_df["Predicted_Revenue"]
)

plt.figure(figsize=(10, 5))

plt.bar(
    test_df["Date"].dt.strftime("%b %Y"),
    test_df["Prediction_Error"]
)

plt.axhline(y=0, linestyle="--")

plt.title("Prediction Error Analysis")
plt.xlabel("Month")
plt.ylabel("Prediction Error (Rs.)")
plt.grid(axis="y")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("prediction_error.png", dpi=200)
plt.close()

print("Chart 3 saved!", flush=True)

# FINAL CHECK
import os

files = [
    "actual_vs_predicted.png",
    "future_revenue_forecast.png",
    "prediction_error.png"
]

print("\n===== FINAL FILE CHECK =====")

for file in files:
    if os.path.exists(file):
        print(file, "- CREATED")
    else:
        print(file, "- NOT CREATED")

print("\nALL VISUALIZATIONS COMPLETED!", flush=True)
