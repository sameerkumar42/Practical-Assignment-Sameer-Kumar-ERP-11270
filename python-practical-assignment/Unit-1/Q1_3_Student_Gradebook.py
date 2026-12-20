
# Q1.3 Immutable Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = []

    for j in range(4):
        mark = float(input("Enter marks of Subject " + str(j + 1) + ": "))
        marks.append(mark)

    student = (roll, name, tuple(marks))
    students.append(student)


students = tuple(students)

results = []
subject_total = [0, 0, 0, 0]
passed_all = 0

print("\n========== STUDENT REPORT ==========")

for student in students:

    roll, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks):
        passed_all += 1

    for j in range(4):
        subject_total[j] += marks[j]

    results.append((name, total, percentage, grade))

    print("\nRoll No:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", format(percentage, ".2f"), "%")
    print("Grade:", grade)


topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\n========== CLASS ANALYTICS ==========")

print("Class Topper:", topper[0])
print("Topper Percentage:", format(topper[2], ".2f"), "%")

print("Lowest Scorer:", lowest[0])
print("Lowest Percentage:", format(lowest[2], ".2f"), "%")

# Subject-wise averages
print("\nSubject-wise Averages:")

for i in range(4):
    average = subject_total[i] / n
    print("Subject", i + 1, ":", format(average, ".2f"))

print("Students passing all subjects:", passed_all)


ranked_students = tuple(
    sorted(results, key=lambda x: x[2], reverse=True)
)

print("\n========== STUDENT RANKING ==========")

for rank, student in enumerate(ranked_students, start=1):
    print(rank, ".", student[0], "-", format(student[2], ".2f"), "%")

ranked_names = tuple(student[0] for student in ranked_students)

print("\nRanked Student Names:", ranked_names)
