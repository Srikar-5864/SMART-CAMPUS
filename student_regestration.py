students = []

def add_student():
    student_name = input("Enter student name: ")
    score = float(input("Enter exam score (0-100): "))

    if 90 <= score <= 100:
        grade = "A"
        remark = "Excellent"
    elif score >= 75:
        grade = "B"
        remark = "Very Good"
    elif score >= 60:
        grade = "C"
        remark = "Good"
    elif score >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"

    student = {
        "name": student_name,
        "score": score,
        "grade": grade,
        "remark": remark
    }

    students.append(student)

    print("\n--- Student Report ---")
    print("Name:", student_name)
    print("Score:", score)
    print("Grade:", grade)
    print("Remark:", remark)


def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- All Students ---")
    for s in students:
        print(s)