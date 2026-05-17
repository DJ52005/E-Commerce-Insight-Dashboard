import pandas as pd
import numpy as np


df = pd.read_csv("Ecommerce_Sales_Data_2024_2025.csv")


print(df.head())

print(df.info())

print(df.isnull().sum())

df = df.drop_duplicates()

df['Order Date'] = pd.to_datetime(df['Order Date'])

df['Month'] = df['Order Date'].dt.month
df['Year'] = df['Order Date'].dt.year

df['Profit Margin'] = (df['Profit'] / df['Sales']) * 100

print(df.head())

df.to_csv("cleaned_ecommerce_data.csv", index=False)

print("Data preprocessing completed successfully!")