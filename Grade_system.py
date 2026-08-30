students = []

num_students = 3

for i in range(num_students):

    print(f"\nEnter details for Student {i + 1}")
    name = input("Enter student name: ")

    while True:
        mark = float(input("Enter student mark (0-100): "))

        if 0 <= mark <= 100:
            break
        else:
            print("Invalid mark! Please enter a mark between 0 and 100.")
    
    if mark >= 90:
        grade = "A"
    elif mark >= 80:
        grade = "B"
    elif mark >= 70:
        grade = "C"
    elif mark >= 60:
        grade = "D"
    else:
        grade = "F"

    students.append({
        "name": name,
        "mark": mark,
        "grade": grade
    })

print("\n===== Student Grade Report =====")

for student in students:
    print(
        f"Name: {student['name']} | "
        f"Mark: {student['mark']} | "
        f"Grade: {student['grade']}"
    )
