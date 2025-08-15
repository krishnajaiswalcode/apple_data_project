import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("apple_products.csv")
# print(data.head())
# print(data.isnull().sum())
# print(data.describe())

df = pd.DataFrame(data)
highest_rated = df.sort_values(by=["Number Of Ratings"],ascending=False)
highest_rated = highest_rated.head(10)
# print(highest_rated["Product Name"])

plt.figure(figsize=(8, 6))
plt.scatter(df['Sale Price'], df['Star Rating'], color='red')
plt.title("Scatter Plot - Relationship between Sale Price and Star Rating")
plt.xlabel("Sale Price")
plt.ylabel("Star Rating")
plt.show()