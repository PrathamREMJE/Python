#import required lib
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Load the tips dataset
tips = sns.load_dataset('tips')

#1. Extract total_bill and tip as NumPy arrays (2m)
total_bill_np = tips['total_bill'].to_numpy()
tip_np = tips['tip'].to_numpy()
print("NumPy Array - total_bill:\n",total_bill_np[:10])
print("NumPy Array - tip:\n",tip_np[:10])

#2. Detect missing values in tip and total_bill. (5m)
missing_total_bill = tips["total_bill"].isna().sum()
missing_tip = tips['tip'].isna().sum()
print("Missing total_bill values:\n",missing_total_bill)
print("Missing tip values:\n",missing_tip)

# 3. Fill missing tip with the median. (5m)
median_tip = tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)

print("\nMedian tip:",median_tip)
print("Missing tip values after filling:",tips['tip'].isna().sum())

# 4. Rank customers by tip percentage. (5m)