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

#line graph - Subject Wise Avg
plt.plot(
    subjects,
    sub_avg,
    color='pink',
    marker='*',
    linestyle="-",
    linewidth=2,
    markersize=8
)

plt.title("Subject Wise Average")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()

plt.bar(
    students,
    std_avg,
    color=["blue","green","orange","purple","red"]
)

plt.title("Student wise average")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()