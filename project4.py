marks = [78, 45, 92, 67, 88, 34, 56, 100, 73, 81,
         39, 65, 97, 58, 21, 49, 90, 76, 84, 69]

total_students = len(marks)
highest = max(marks)
lowest = min(marks)
average = sum(marks) / total_students
passed = 0
failed = 0

for mark in marks:
    if mark >= 40:
        passed += 1
    else:
        failed += 1

hundred = marks.count(100)
pass_percentage = (passed / total_students) * 100
ascending = sorted(marks)
descending = sorted(marks, reverse=True)
second_highest = ascending[-2]
second_lowest = ascending[1]

all_passed = all(mark >= 40 for mark in marks)
any_failed = any(mark < 40 for mark in marks)

search = int(input("Enter a mark to search: "))
if search in marks:
    print(search, "is present in the list.")
else:
    print(search, "is not present in the list.")

grade_A = 0
grade_B = 0
grade_C = 0
grade_D = 0
grade_E = 0
grade_F = 0

for mark in marks:
    if mark >= 90:
        grade_A += 1
    elif mark >= 80:
        grade_B += 1
    elif mark >= 70:
        grade_C += 1
    elif mark >= 60:
        grade_D += 1
    elif mark >= 40:
        grade_E += 1
    else:
        grade_F += 1

print("\n----- Student Marks Report -----")
print("Total Students:", total_students)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", round(average, 2))
print("Passed:", passed)
print("Failed:", failed)
print("Students Scoring 100:", hundred)
print("Pass Percentage:", round(pass_percentage, 2), "%")
print("\nMarks in Ascending Order:", ascending)
print("Marks in Descending Order:", descending)
print("Second Highest Marks:", second_highest)
print("Second Lowest Marks:", second_lowest)
print("Did all students pass?", all_passed)
print("Did any student fail?", any_failed)
print("\nGrade Distribution")
print("Grade A:", grade_A)
print("Grade B:", grade_B)
print("Grade C:", grade_C)
print("Grade D:", grade_D)
print("Grade E:", grade_E)
print("Grade F:", grade_F)
