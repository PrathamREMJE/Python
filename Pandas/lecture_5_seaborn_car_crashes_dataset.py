import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Load the car_crashes dataset
car_crashes = sns.load_dataset('car_crashes')
print(car_crashes)

# # 1. Create a NumPy Array of total crashes from the dataset
total_crashes_np = car_crashes['total'].to_numpy()
print("NumPy Array - Total Crashes:\n", total_crashes_np)


# # 2. Create a Series for alcohol-related crashes
total_crashes_by_alcohol_np = car_crashes['alcohol'].to_numpy()
print("NumPy Array - Series of Crashes By alcohol:\n", total_crashes_by_alcohol_np)

# 3. Fill missing values and fill missing entries in not_distracted using the column mean
median_not_distracted = car_crashes['not_distracted'].mean()
car_crashes['not_distracted'] = car_crashes['not_distracted'].fillna(median_not_distracted)
print("\nMedian Not Distracted:",median_not_distracted)
print("\nFilling Not Distracted Missing Values:\n",car_crashes['not_distracted'])

#Select all Rows where speeding is greater than median
median_speeding = car_crashes['speeding'].mean()
if car_crashes['speeding'] > median_speeding:
    print("\nRows Where Speeding is greater than median:\n",(car_crashes))
