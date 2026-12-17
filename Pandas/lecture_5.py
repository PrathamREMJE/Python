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

#Scatter Plot 2
study_hrs = np.array([1,2,3,4,5,6,7])
stud_marks = np.array([40,78,56,85,60,96,74])
plt.scatter(study_hrs,stud_marks,color="green")
plt.title("Study hours vs Marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid(True)  
plt.show()

#Histogram
all_marks = marks.flatten()
plt.hist(
    all_marks,
    bins = 5,
    color = "skyblue",
    edgecolor="black"
)

plt.title("Distribution of students marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()


