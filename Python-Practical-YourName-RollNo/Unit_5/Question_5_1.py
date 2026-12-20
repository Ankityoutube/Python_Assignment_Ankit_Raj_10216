# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

folder = Path(__file__).parent
csv_path = folder / "sales_data.csv"

data = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 60],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
    [1004, "2026-11-04", "West", "Furniture", "Chair", 1, 3500],
    [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15],
    [1006, "2026-11-06", "South", "Electronics", "Headphones", 2, 1800],
    [1007, "2026-11-07", "East", "Furniture", "Desk", 1, 6000],
    [1008, "2026-11-08", "West", "Stationery", "Notebook", 8, 60],
    [1009, "2026-11-09", "North", "Electronics", "Mouse", 4, 500],
    [1010, "2026-11-10", "South", "Furniture", "Chair", 2, 3500],
    [1011, "2026-11-11", "East", "Stationery", "Pen", 30, 15],
    [1012, "2026-11-12", "West", "Electronics", "Keyboard", 3, 1200],
    [1013, "2026-11-13", "North", "Furniture", "Desk", 1, 6000],
    [1014, "2026-11-14", "South", "Stationery", "Notebook", None, 60],
    [1015, "2026-11-15", "East", "Electronics", "Headphones", 1, None],
    [1016, "2026-11-16", "West", "Furniture", "Chair", 2, 3500],
    [1017, "2026-11-17", "North", "Stationery", "Pen", 15, 15]
]

columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)
df.to_csv(csv_path, index=False)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nMissing values before cleaning:")
print(df.isna().sum())

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])

units_series = df["Units_Sold"]
price_series = df["Unit_Price"]
df["Total_Sales"] = units_series * price_series

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\n--- LOC FILTER: North region ---")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]].to_string(index=False))

print("\n--- ILOC: First five rows ---")
print(df.iloc[:5].to_string(index=False))

print("\n--- GROUPED BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- GROUPED BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

cleaned_path = folder / "cleaned_sales_data.csv"
df.to_csv(cleaned_path, index=False)
print("\nSaved:", csv_path.name, "and", cleaned_path.name)
