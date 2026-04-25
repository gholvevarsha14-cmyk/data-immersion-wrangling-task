import pandas as pd

# Load dataset
df = pd.read_csv("messy_ecommerce_sales_data.csv")

print(df.columns)
df.columns = df.columns.str.strip()
print(df.columns)

print(df.head())
print(df.info())
print(df.describe())

# missing values
print(df.isnull().sum())

# Remove dublicate rows
df = df.drop_duplicates()
print(df)

# Unique values
print(df["Product"].unique())

# fill missing values
df = df.fillna("Unknown")
print(df)

# standerdize date format
df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed", errors="coerce")
print(df)


df["Product"] = df["Product"].str.strip()
df["Product"] = df["Product"].str.lower()
print(df)


df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
print(df)

# fix missing values
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
print(df)

# standerdize category name
df.columns = df.columns.str.strip().str.replace(" ", "_")
df["Category"] = df["Category"].str.strip().str.title()
print(df)

# Convert Price to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Convert Total to numeric
df["Total"] = pd.to_numeric(df["Total"], errors="coerce")

# Round values to 2 decimal places

df["Price"] = df["Price"].round(2)
df["Total"] = df["Total"].round(2)

# Total prize
df["Total"] = df["Quantity"] * df["Price"]
print(df)

# save cleaned dataset
df.to_csv("cleaned_ecommerce_data.csv", index=False)
print(df)
