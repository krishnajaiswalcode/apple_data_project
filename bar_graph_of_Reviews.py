import pandas as pd
import numpy as np
import plotly.express as px

data = pd.read_csv("apple_products.csv")
# print(data.head())
# print(data.isnull().sum())
# print(data.describe())


highest_rated = data.sort_values(by=["Number Of Reviews"],ascending=False)
highest_rated = highest_rated.head(10)
# print(highest_rated["Product Name"])


iphones = highest_rated["Product Name"].value_counts()
label = iphones.index
counts = highest_rated["Number Of Reviews"]
figure = px.bar(highest_rated, x=label,y=counts,title="Number of Reviews of highest Rated Iphone")
figure.show()


