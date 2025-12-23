marks = [85, 92, 78, 60, 55]


total = 0

for m in marks:
    total = total + m

average = total / len(marks)


highest = marks[0]

for m in marks:
    if m > highest:
        highest = m


grades = []

for m in marks:
    if m >= 90:
        grades.append("A")
    elif m >= 75:
        grades.append("B")
    elif m >= 60:
        grades.append("C")
    else:
        grades.append("F")


print("Marks:", marks)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Grades:", grades)






attendance_data = [
    (101, ['P', 'A', 'P', 'P', 'P']),
    (102, ['P', 'P', 'P', 'A', 'P']),
    (103, ['A', 'A', 'P', 'P', 'A'])
]


percentages = {}

for student in attendance_data:
    student_id = student[0]
    record = student[1]

    present = 0
    for day in record:
        if day == 'P':
            present = present + 1

    percentage = (present / len(record)) * 100
    percentages[student_id] = percentage


low_attendance = []

for student_id in percentages:
    if percentages[student_id] < 75:
        low_attendance.append(student_id)


days = len(attendance_data[0][1])
daily_absences = []

for i in range(days):
    count = 0
    for student in attendance_data:
        if student[1][i] == 'A':
            count = count + 1
    daily_absences.append(count)


print("\nAttendance Percentage:")
for student_id in percentages:
    print(student_id, ":", percentages[student_id], "%")

print("Low Attendance Students:", low_attendance)
print("Daily Absences:", daily_absences)
