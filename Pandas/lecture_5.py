import numpy as np
import matplotlib.pyplot as plt

#Student Names
students=np.array(['Charu','Bharat','Swara','Ashish','Rohan'])

#Marks
marks = np.array([
    [78,85,94,82],
    [89,35,96,79],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])

subjects = ["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

#calculate subject wise average
sub_avg = marks.mean(axis=0)

#calculate student wise average
std_avg = marks.mean(axis=1)

print("Subject wise average:",sub_avg)
print("Student wise average:",std_avg)

#Scatter Plot - Student Performance
plt.scatter(
    sub_avg,
    sub_avg[:5],
    color="orange",
    s = 100
)

plt.title("Scatter plot demonstration")
plt.xlabel("Subject average")
plt.ylabel("Student average")
plt.grid(True)
plt.show()
