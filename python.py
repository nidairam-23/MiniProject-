import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', None)
df = pd.read_csv('sales.csv')
df.head()

print(df.isnull().sum())
df.fillna(0, inplace=True)
df['Date'] = pd.to_datetime(df['Date'])
df.info()
print(df.info)
df['Total_Sales'] = np.multiply(df['Units_Sold'],df['Unit_Price'])
df.head()
print(df.head)

total_revenue = df['Total_Sales'].sum()
avg_units = df.groupby('Product')['Units_Sold'].mean()
top_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

print(f"Total Revenue: (total_revenue)")
print("\n Average Units Solid per Product:\n",avg_units)
print("\n Top Selling Product:(top_product)")

'''plt.figure(figsize=(8,5))
plt.plot(df['Date'],df['Total_Sales'],marker='o',color='blue')
plt.title('Daily Sales Trend')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.grid(True)
plt.show()'''

product_sales = df.groupby('Product')['Total_Sales'].sum()
plt.figure(figsize=(8,5))
plt.bar(product_sales.index, product_sales.values,color=["orange","green","purple"])
plt.title('Daily Sales by Product')
plt.xlabel('Product')
plt.ylabel('Sales Amount')
plt.show()
