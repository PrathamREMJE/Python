import pandas as pd
import matplotlib.pyplot as plt
#Read sales dataset
df = pd.read_csv("sales.csv")

#Creating Revenue Column
df["Revenue"] = df["Quantity"] * df["Price"]
print(df)