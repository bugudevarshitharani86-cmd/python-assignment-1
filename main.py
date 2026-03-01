from student import Marks

student_list = []

student1 = Marks(101, "Aarya", {"Math": 90, "Physics": 85, "Chemistry": 88})
student2 = Marks(102, "Rhea", {"Math": 78, "Physics": 82, "Chemistry": 80})

student_list.append(student1)
student_list.append(student2)


print("----- Student Details -----")

for student in student_list:
    details = student.get_details()
    total = student.calculate_total()
    print("ID:", details[0], "Name:", details[1], "Total Marks:", total)


print("\n----- Total Number of Students -----")
print("Total Students:", len(student_list))


print("\n----- Student Names -----")
for student in student_list:
    details = student.get_details()
    print(details[1])


print("\n----- Adding New Subject to Aarya -----")
student1.marks["Biology"] = 92


print("\n----- Updating Marks of Math for Rhea -----")
student2.marks["Math"] = 85


print("\n----- Displaying Subjects of Aarya -----")
for subject in student1.marks.keys():
    print(subject)


print("\n----- Displaying Marks of Aarya -----")
for mark in student1.marks.values():
    print(mark)


print("\n----- Average Marks of Each Student -----")
for student in student_list:
    details = student.get_details()
    average = student.calculate_average()
    print("Name:", details[1], "Average:", average)


print("\n----- Student with Highest Total Marks -----")

highest = 0
top_student = None

for student in student_list:
    total = student.calculate_total()
    if total > highest:
        highest = total
        top_student = student

details = top_student.get_details()
print("Top Student:", details[1], "Total Marks:", highest)


print("\n----- Student Names in Reverse Order -----")

for student in reversed(student_list):
    details = student.get_details()
    print(details[1])


print("-------------end of program-------------")
