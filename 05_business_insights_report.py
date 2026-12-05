
import pandas as pd
import numpy as np

print("Creating Business Insights Report...")

# Load project datasets
df = pd.read_csv("cleaned_historical_sales_data.csv")
test = pd.read_csv("model_test_predictions.csv")
forecast = pd.read_csv("future_revenue_forecast.csv")

# Calculate model evaluation metrics
actual = test["Actual_Revenue"].to_numpy()
predicted = test["Predicted_Revenue"].to_numpy()

errors = actual - predicted

mae = np.mean(np.abs(errors))
rmse = np.sqrt(np.mean(errors ** 2))
mape = np.mean(np.abs(errors / actual)) * 100

# Historical insights
total_revenue = df["Revenue"].sum()
total_orders = df["Orders"].sum()
total_units = df["Units_Sold"].sum()

average_monthly_revenue = df["Revenue"].mean()

best_month = df.loc[
    df["Revenue"].idxmax()
]

lowest_month = df.loc[
    df["Revenue"].idxmin()
]

yearly_revenue = df.groupby("Year")["Revenue"].sum()

# Forecast insights
forecast["Date"] = pd.to_datetime(forecast["Date"])

highest_forecast = forecast.loc[
    forecast["Predicted_Revenue"].idxmax()
]

lowest_forecast = forecast.loc[
    forecast["Predicted_Revenue"].idxmin()
]

average_forecast = forecast["Predicted_Revenue"].mean()

forecast_growth = (
    (forecast["Predicted_Revenue"].iloc[-1] -
     forecast["Predicted_Revenue"].iloc[0])
    / forecast["Predicted_Revenue"].iloc[0]
) * 100

# Create report content
report = []

report.append("=" * 65)
report.append("PREDICTIVE ANALYTICS USING HISTORICAL DATA")
report.append("BUSINESS INSIGHTS AND FORECASTING REPORT")
report.append("=" * 65)

report.append("\n1. PROJECT OVERVIEW")
report.append("-" * 65)
report.append("Project: Predictive Analytics Using Historical Data")
report.append("Dataset: Simulated Historical Sales Dataset")
report.append("Historical Period: January 2023 - December 2025")
report.append("Total Historical Records: " + str(len(df)))
report.append("Forecast Period: January 2026 - June 2026")

report.append("\n2. HISTORICAL SALES ANALYSIS")
report.append("-" * 65)
report.append("Total Revenue: Rs. " + f"{total_revenue:,.2f}")
report.append("Total Orders: " + str(total_orders))
report.append("Total Units Sold: " + str(total_units))
report.append(
    "Average Monthly Revenue: Rs. "
    + f"{average_monthly_revenue:,.2f}"
)

report.append("\nYear-wise Revenue:")
for year, revenue in yearly_revenue.items():
    report.append(
        str(year) + ": Rs. " + f"{revenue:,.2f}"
    )

report.append("\nHighest Revenue Month:")
report.append(
    best_month["Month"] + " " + str(best_month["Year"])
    + " - Rs. " + f"{best_month['Revenue']:,.2f}"
)

report.append("\nLowest Revenue Month:")
report.append(
    lowest_month["Month"] + " " + str(lowest_month["Year"])
    + " - Rs. " + f"{lowest_month['Revenue']:,.2f}"
)

report.append("\n3. MODEL INFORMATION")
report.append("-" * 65)
report.append("Algorithm: Linear Regression")
report.append("Additional Features: Seasonal Sin and Cos")
report.append("Training Records: 30")
report.append("Testing Records: 6")

report.append("\n4. MODEL PERFORMANCE")
report.append("-" * 65)
report.append("Mean Absolute Error (MAE): Rs. " + f"{mae:,.2f}")
report.append("Root Mean Squared Error (RMSE): Rs. " + f"{rmse:,.2f}")
report.append("Mean Absolute Percentage Error (MAPE): "
              + f"{mape:.2f}%")

report.append("\n5. FUTURE REVENUE FORECAST")
report.append("-" * 65)

for _, row in forecast.iterrows():
    report.append(
        row["Date"].strftime("%B %Y")
        + ": Rs. "
        + f"{row['Predicted_Revenue']:,.2f}"
    )

report.append("\nAverage Forecast Revenue: Rs. "
              + f"{average_forecast:,.2f}")

report.append(
    "\nHighest Forecast: "
    + highest_forecast["Date"].strftime("%B %Y")
    + " - Rs. "
    + f"{highest_forecast['Predicted_Revenue']:,.2f}"
)

report.append(
    "\nLowest Forecast: "
    + lowest_forecast["Date"].strftime("%B %Y")
    + " - Rs. "
    + f"{lowest_forecast['Predicted_Revenue']:,.2f}"
)

report.append(
    "\nForecast change from January to June: "
    + f"{forecast_growth:.2f}%"
)

report.append("\n6. KEY BUSINESS INSIGHTS")
report.append("-" * 65)

report.append(
    "1. The dataset contains 36 months of simulated historical sales."
)

report.append(
    "2. Historical revenue shows a growing overall business trend."
)

report.append(
    "3. The model uses time and seasonal features to predict revenue."
)

report.append(
    "4. The test-set MAPE is "
    + f"{mape:.2f}%."
)

report.append(
    "5. " + highest_forecast["Date"].strftime("%B %Y")
    + " has the highest predicted revenue in the forecast period."
)

report.append(
    "6. The forecast estimates monthly revenue trends, "
    "not guaranteed actual sales."
)

report.append("\n7. CONCLUSION")
report.append("-" * 65)

report.append(
    "The project demonstrates how historical sales data can be "
    "cleaned, analyzed and used to build a revenue forecasting model."
)

report.append(
    "Linear Regression with seasonal features was trained and "
    "evaluated using a chronological train-test split."
)

report.append(
    "The generated forecasts provide an illustrative view of "
    "possible future revenue trends."
)

report.append(
    "The dataset is simulated and the predictions should not be "
    "treated as actual company sales or guaranteed business results."
)

report.append("\n" + "=" * 65)
report.append("END OF REPORT")
report.append("=" * 65)

# Save report
with open(
    "predictive_analytics_business_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("\n".join(report))

print("\nBusiness insights report created successfully!")
print("File: predictive_analytics_business_report.txt")
print("\nReport contains:")
print("1. Historical Sales Analysis")
print("2. Model Information")
print("3. Model Performance")
print("4. Future Revenue Forecast")
print("5. Key Business Insights")
print("6. Project Conclusion")
print("\nTask 3 report generation completed!")
