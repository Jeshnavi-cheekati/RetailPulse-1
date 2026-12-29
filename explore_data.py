
import pandas as pd
import numpy as np

# 1. Load dataset
file_path = r"C:\GROWW\RetailPulse\data\Online Retail.xlsx"
df = pd.read_excel(file_path)

print("=" * 50)
print("RETAILPULSE - DATA EXPLORATION REPORT")
print("=" * 50)

# 2. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Rows and Columns:", df.shape)
print("Columns:", df.columns.tolist())

# 3. Data types
print("\n2. DATA TYPES")
print(df.dtypes)

# 4. Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum())

print("\nMissing Percentage")
print((df.isnull().mean() * 100).round(2))

# 5. Duplicates
print("\n4. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 6. Numerical statistics
print("\n5. NUMERICAL STATISTICS")
print(df.describe())

# 7. Business information
print("\n6. BUSINESS INFORMATION")
print("Countries:", df["Country"].nunique())
print("Products:", df["StockCode"].nunique())
print("Customers:", df["CustomerID"].nunique())

# 8. Transaction dates
print("\n7. DATE RANGE")
print("Start:", df["InvoiceDate"].min())
print("End:", df["InvoiceDate"].max())

# 9. Unusual transactions
print("\n8. DATA QUALITY CHECKS")

print("Negative quantities:",
      (df["Quantity"] < 0).sum())

print("Invalid prices:",
      (df["UnitPrice"] <= 0).sum())

print("Cancelled invoice rows:",
      df["InvoiceNo"].astype(str).str.startswith("C").sum())

# 10. Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\n9. PRELIMINARY REVENUE ANALYSIS")
print("Signed transaction value:", df["Revenue"].sum())
print("Positive transaction value:",
      df.loc[df["Revenue"] > 0, "Revenue"].sum())
print("Negative transaction value:",
      df.loc[df["Revenue"] < 0, "Revenue"].sum())

print("\nEXPLORATION COMPLETED!")
