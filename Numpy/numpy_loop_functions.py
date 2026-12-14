import numpy as np
students = np.array(["Sneha","Minakshi","Darshana","Dev","Harshit"])
print(students)

marks = np.array([
    [15,43,44,75,72]
    [43,35,86,98,12]
    [56,89,57,63,72]
    [78,85,96,88,82]
    [59,65,74,72,81]
])

stud_avg = marks.mean(axis=1)
print(stud_avg)

sub_avg = marks.mean(axis=0)
print(sub_avg)

failed = (marks<40).sum(axis = 1)
print(failed)

sup = students[stud_avg < 50]
print(sup)

max = marks.max(axis=0)
print(max)

min = marks.min(axis=0)
print(min)

