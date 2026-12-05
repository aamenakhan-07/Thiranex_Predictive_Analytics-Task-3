
import pandas as pd
import numpy as np

print("=" * 55)
print("PREDICTIVE ANALYTICS - REVENUE FORECASTING")
print("=" * 55)

# Load cleaned historical dataset
df = pd.read_csv("cleaned_historical_sales_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Prepare time and seasonal features
df["Time_Index"] = np.arange(len(df))

df["Season_Sin"] = np.sin(
    2 * np.pi * df["Month_Number"] / 12
)

df["Season_Cos"] = np.cos(
    2 * np.pi * df["Month_Number"] / 12
)

# Prepare input features and target
X = df[
    ["Time_Index", "Season_Sin", "Season_Cos"]
].to_numpy()

y = df["Revenue"].to_numpy()

# Chronological train-test split
split_point = len(df) - 6

X_train = X[:split_point]
X_test = X[split_point:]

y_train = y[:split_point]
y_test = y[split_point:]

# Add intercept column
X_train_model = np.column_stack([
    np.ones(len(X_train)),
    X_train
])

X_test_model = np.column_stack([
    np.ones(len(X_test)),
    X_test
])

# Train Linear Regression using least squares
coefficients = np.linalg.lstsq(
    X_train_model,
    y_train,
    rcond=None
)[0]

# Predict test period
test_predictions = X_test_model @ coefficients

# Evaluate model
errors = y_test - test_predictions

mae = np.mean(np.abs(errors))
rmse = np.sqrt(np.mean(errors ** 2))

non_zero = y_test != 0
mape = np.mean(
    np.abs(errors[non_zero] / y_test[non_zero])
) * 100

print("\n1. MODEL INFORMATION")
print("Model: Linear Regression with Seasonal Features")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

print("\n2. MODEL EVALUATION")
print("MAE: ₹", round(mae, 2))
print("RMSE: ₹", round(rmse, 2))
print("MAPE:", round(mape, 2), "%")

# Save actual vs predicted test results
test_results = pd.DataFrame({
    "Date": df["Date"].iloc[split_point:].dt.strftime("%Y-%m-%d"),
    "Actual_Revenue": y_test,
    "Predicted_Revenue": np.round(test_predictions, 2)
})

test_results.to_csv(
    "model_test_predictions.csv",
    index=False
)

print("\n3. TEST PREDICTIONS")
print(test_results.to_string(index=False))

# Forecast next 6 months
future_dates = pd.date_range(
    start=df["Date"].max() + pd.DateOffset(months=1),
    periods=6,
    freq="MS"
)

future_time = np.arange(
    len(df),
    len(df) + 6
)

future_months = future_dates.month

future_sin = np.sin(
    2 * np.pi * future_months / 12
)

future_cos = np.cos(
    2 * np.pi * future_months / 12
)

future_X = np.column_stack([
    np.ones(6),
    future_time,
    future_sin,
    future_cos
])

future_predictions = future_X @ coefficients

# Save future forecast
forecast = pd.DataFrame({
    "Date": future_dates.strftime("%Y-%m-%d"),
    "Predicted_Revenue": np.round(
        future_predictions, 2
    )
})

forecast.to_csv(
    "future_revenue_forecast.csv",
    index=False
)

print("\n4. FUTURE REVENUE FORECAST")
print(forecast.to_string(index=False))

print("\n5. OUTPUT FILES CREATED")
print("1. model_test_predictions.csv")
print("2. future_revenue_forecast.csv")

print("\nPredictive model completed successfully!")
print("=" * 55)
