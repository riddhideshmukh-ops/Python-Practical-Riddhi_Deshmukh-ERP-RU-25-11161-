

# Unit 5 - Q5.1
# Sales Data Cleaning and Analysis

import pandas as pd
import numpy as np

# Creating DataFrame
data = {
    "Order_ID": range(1, 16),
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],

    "Category": ["Food", "Clothes", "Food", "Books", "Books",
                 "Food", "Clothes", "Books", "Food", "Clothes",
                 "Books", "Food", "Clothes", "Books", "Food"],

    "Product": ["Rice", "Shirt", "Tea", "Novel", "Pen",
                "Oil", "Jeans", "Diary", "Milk", "Top",
                "Pencil", "Wheat", "Jacket", "Story", "Coffee"],

    "Units_Sold": [5, 2, 4, 3, np.nan, 6, 2, 5, 4, 3,
                   8, np.nan, 2, 4, 5],

    "Unit_Price": [50, 500, 100, 200, 20, 150, 700,
                   80, 60, 400, 10, 45, np.nan, 150, 250]
}

df = pd.DataFrame(data)

# Add duplicate rows as required
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate total sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:")
print(df)

# Using loc
print("\nNorth Region:")
print(df.loc[df["Region"] == "North"])

# Using iloc
print("\nFirst Five Rows:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical Summary
print("\nStatistical Description:")
print(df["Total_Sales"].describe())
