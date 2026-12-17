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
# missing_total_bill = car_crashes['total_bill'].isna().sum()
# missing_tip = car_crashes['tip'].isna().sum()
# print("\nMissing total_bill values:", missing_total_bill)
# print("Missing tip values:", missing_tip)

# # 3. Fill missing values and fill missing entries in not_distracted using the column mean
# median_tip = car_crashes['tip'].median()
# car_crashes['tip'] = car_crashes['tip'].fillna(median_tip)
# print("\nMedian tip:", median_tip)
# print("Missing tip values after filling:", car_crashes['tip'].isna().sum())

# # 4. Rank customers by tip percentage (highest percentage = rank 1)
# car_crashes['tip_percent'] = (car_crashes['tip'] / car_crashes['total_bill']) * 100
# car_crashes['tip_rank'] = car_crashes['tip_percent'].rank(ascending=False, method='min')

# top_ranked = car_crashes.sort_values('tip_rank')[['total_bill', 'tip', 'tip_percent', 'tip_rank']].head(5)
# print("\nTop 5 ranked customers by tip percentage:")
# print(top_ranked)

# # 5. Scatter plot total bill vs tip
# plt.figure(figsize=(8, 6))
# plt.scatter(car_crashes['total_bill'], car_crashes['tip'])
# plt.xlabel('Total Bill ($)')
# plt.ylabel('Tip ($)')
# plt.title('Scatter Plot: Total Bill vs Tip')
# plt.grid(True)
# plt.tight_layout()
# plt.show()