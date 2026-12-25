students = {
    "Alex": [80, 90, 75, 85, 70],
    "Sarah": [95, 92, 88, 96, 90],
    "John": [60, 65, 70, 55, 75]
}

def calculate_averages(students):
    result = {}
    for student in students.keys():
        total = sum(students[student])
        try:
            average = total / len(students[student])
        except ZeroDivisionError:
            average = None
        result[student] = average
    return result

def determine_grade(averages):
    result = {}

    for student in averages:
        if averages[student] is None:
            grade = "N/A"
        elif averages[student] >= 90:
            grade = 'A'
        elif averages[student] >= 75:
            grade = 'B'
        elif averages[student] >= 65:
            grade = 'C'
        elif averages[student] >= 50:
            grade = 'D'
        else:
            grade = 'F'

        result[student] = grade

    return result

averages = calculate_averages(students)
grades = determine_grade(averages)
def display_info(averages, grades):
    for student in students.keys():
        print(f"Name: {student}")
        print(f"Average: {averages[student]}")
        print(f"Grade: {grades[student]}")

display_info(averages, grades)

# Deterimining the class average
valid_averages = [
    average for average in averages.values()
    if average is not None
]
class_average = round(sum(valid_averages) / len(valid_averages), 1) if valid_averages else None
print(f"Class Average: {class_average}")

# Determining the top student
valid_averages = {
    student: average
    for student, average in averages.items()
    if average is not None
}

if valid_averages:
    top_student = max(valid_averages, key=valid_averages.get)
    print(f"Top Student: {top_student}")
else:
    print("No students have valid marks.")
