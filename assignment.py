# Student Performance Management System

# List - maintain list of all students
students = []

# Dictionary - store student details
student1 = {
    "id": 101,
    "name": "Rahul",
    "scores": [78, 85, 72],
    "subjects": {"Python", "DBMS", "Java"}
}

student2 = {
    "id": 102,
    "name": "Priya",
    "scores": [65, 74, 81],
    "subjects": {"Python", "DBMS", "Java"}
}

student3 = {
    "id": 103,
    "name": "Amit",
    "scores": [35, 42, 38],
    "subjects": {"Python", "DBMS", "Java"}
}

# Add students to list
students.append(student1)
students.append(student2)
students.append(student3)


# Tuple - immutable student data
student1_info = (101, "Rahul", "2004-05-12")
student2_info = (102, "Priya", "2004-08-20")
student3_info = (103, "Amit", "2003-11-15")


# Display student details
for student in students:

    print("\n-----------------------------")
    print("Student ID:", student["id"])
    print("Student Name:", student["name"])

    # Integer and Float - calculate average
    total = sum(student["scores"])
    average = total / len(student["scores"])

    print("Scores:", student["scores"])
    print("Average Score:", average)

    # Set - display unique subjects
    print("Subjects:", student["subjects"])

    # Boolean - pass/fail
    passed = average >= 40

    print("Passed:", passed)

    # String - formatted message
    if passed:
        print(student["name"], "has passed.")
    else:
        print(student["name"], "has failed.")


# Print names of students who passed
print("\n=============================")
print("Students Who Passed:")
print("=============================")

for student in students:

    average = sum(student["scores"]) / len(student["scores"])

    if average >= 40:
        print(student["name"])