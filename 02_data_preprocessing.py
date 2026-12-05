
import pandas as pd

print("=" * 50)
print("HISTORICAL SALES DATA PREPROCESSING")
print("=" * 50)

# Load original dataset
df = pd.read_csv("historical_sales_data.csv")

print("\n1. ORIGINAL DATASET")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Check missing values
print("\n2. MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# Remove duplicate records
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

print("\nDuplicate records removed:", duplicates)

# Convert numeric columns into numeric data types
numeric_columns = [
    "Revenue",
    "Orders",
    "Units_Sold",
    "Marketing_Spend"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Handle missing numeric values using median
for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Remove rows with invalid dates
df = df.dropna(subset=["Date"])

# Fill missing Month and Year using Date
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.strftime("%B")

# Sort records by date
df = df.sort_values("Date").reset_index(drop=True)

# Create additional time-based features
df["Month_Number"] = df["Date"].dt.month
df["Quarter"] = df["Date"].dt.quarter

# Check missing values after cleaning
print("\n3. MISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("cleaned_historical_sales_data.csv", index=False)

print("\n4. CLEANED DATASET")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nFirst 5 Cleaned Records:")
print(df.head())

print("\n5. FINAL SUMMARY")
print("Total Revenue: ₹", round(df["Revenue"].sum(), 2))
print("Total Orders:", df["Orders"].sum())
print("Total Units Sold:", df["Units_Sold"].sum())

print("\nCleaned dataset saved successfully!")
print("File: cleaned_historical_sales_data.csv")

print("=" * 50)
