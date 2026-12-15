import pandas as pd
df = pd.read_csv('sales.csv')
print(df)

#display first five records
print("-----------First Five Records--------------")
print(df.head())

#display last five records
print("-----------Last Five Records--------------")
print(df.tail())

#Check Number of rows and columns
print("----------------Rows and Cols-------------")
print(df.shape)

#Understand cols database and not null types
print("----------------Columns Info--------------")
print(df.info())

#Statistical summary about dataframe 
print("----------------Summary--------------")
print(df.describe())

#Unique Category 
print("----------------Unique Category--------------")
print(df["Category"].unique())

#Unique Category Count
print("----------------Unique Category Count--------------")
print(df["Category"].value_counts())