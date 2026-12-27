import pandas as pd

df = pd.read_csv("data/raw/raw_retail_sales.csv")

print("FIRST 5 ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nNUMERICAL DATA SUMMARY")
print(df.describe())

print("\nORDER STATUS COUNT")
print(df["Order_Status"].value_counts())

print("\nCATEGORY COUNT")
print(df["Category"].value_counts())

print("\nREGION COUNT")
print(df["Region"].value_counts())

clean_df = pd.read_csv("data/cleaned/retail_sales_clean.csv")

print("\nCLEANED DATASET SHAPE")
print(clean_df.shape)

print("\nMISSING VALUES AFTER CLEANING")
print(clean_df.isnull().sum())

print("\nORDER STATUS AFTER CLEANING")
print(clean_df["Order_Status"].value_counts())