
readme_content = """# Predictive Analytics Using Historical Data

## 1. Project Overview

This project demonstrates Predictive Analytics using historical sales data.

The main objective is to analyze historical revenue trends, preprocess
the dataset, build a predictive model, and forecast future revenue.

**Important:** The dataset used in this project is simulated data
created for educational and internship purposes. It is not actual
Thiranex company data.

## 2. Project Objectives

- Create a historical sales dataset.
- Clean and preprocess the data.
- Analyze historical sales trends.
- Build a revenue prediction model.
- Evaluate model performance.
- Forecast revenue for the next six months.
- Generate visualizations and business insights.

## 3. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Pydroid 3

## 4. Project Dataset

Historical Period: January 2023 - December 2025

Total Records: 36 monthly records

Dataset Columns:
- Date
- Year
- Month
- Revenue
- Orders
- Units_Sold
- Marketing_Spend

## 5. Data Preprocessing

The preprocessing process includes:

- Date format conversion.
- Duplicate record checking.
- Numeric data conversion.
- Handling missing values.
- Invalid date removal.
- Creating Month_Number and Quarter columns.

## 6. Predictive Model

Algorithm: Linear Regression

Additional Features:
- Seasonal Sine
- Seasonal Cosine

Training Records: 30

Testing Records: 6

The dataset was divided chronologically to evaluate the model
using later historical observations.

## 7. Model Evaluation

Mean Absolute Error (MAE): Rs. 68,846.69

Root Mean Squared Error (RMSE): Rs. 89,686.42

Mean Absolute Percentage Error (MAPE): 9.66%

These metrics describe performance on the six-month test period.
They do not guarantee future prediction accuracy.

## 8. Future Revenue Forecast

Forecast Period: January 2026 - June 2026

| Month | Predicted Revenue |
|---|---:|
| January 2026 | Rs. 673,869.95 |
| February 2026 | Rs. 655,815.76 |
| March 2026 | Rs. 646,021.11 |
| April 2026 | Rs. 649,870.73 |
| May 2026 | Rs. 669,093.36 |
| June 2026 | Rs. 701,298.56 |

These are illustrative model predictions based on simulated data.

## 9. Visualizations

The project generates three visualizations:

1. actual_vs_predicted.png
2. future_revenue_forecast.png
3. prediction_error.png

## 10. Project Files

- 01_create_historical_dataset.py
- 02_data_preprocessing.py
- 03_predictive_model.py
- 04_visualize_predictions.py
- 05_business_insights_report.py
- 06_create_readme.py
- historical_sales_data.csv
- cleaned_historical_sales_data.csv
- model_test_predictions.csv
- future_revenue_forecast.csv
- actual_vs_predicted.png
- future_revenue_forecast.png
- prediction_error.png
- predictive_analytics_business_report.txt
- README.md

## 11. Limitations

- The dataset is simulated, not actual company data.
- Only 36 months of historical records are available.
- The testing period contains only six observations.
- The model may not capture sudden changes in revenue.
- Predictions should not be treated as guaranteed business results.

## 12. Conclusion

This project demonstrates the use of Python for data preprocessing,
historical sales analysis, predictive modeling, and revenue forecasting.

It provides practical learning experience in data analytics and
predictive analytics using Python.

---
Project: Predictive Analytics Using Historical Data
Internship: Thiranex
"""

with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme_content)

print("==========================================")
print("       README CREATED SUCCESSFULLY")
print("==========================================")
print("File: README.md")
print("Location: TASK 3 folder")
print("Project documentation is ready!")
print("==========================================")
