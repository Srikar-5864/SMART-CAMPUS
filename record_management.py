students = []


def add_student_records():
    students.clear()

    n = int(input("Enter number of students: "))

    for i in range(n):
        print(f"\nEnter details for student {i+1}")

        name = input("Name: ")
        age = int(input("Age: "))

        grades = []
        num_grades = int(input("How many grades? "))

        for j in range(num_grades):
            mark = int(input(f"Enter grade {j+1}: "))
            grades.append(mark)

        students.append({
            "name": name,
            "age": age,
            "grades": grades
        })

    print("\nStudent records added successfully.")


def view_students():
    print("\n=== Student Records ===")

    if not students:
        print("No records found.")
        return

    for student in students:
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Grades:", student["grades"])
        print("-----------------------")


def event_analysis():
    print("\n=== Event Participation Input ===")

    event_A = set(input("Enter Event A participants (comma separated): ").split(","))
    event_B = set(input("Enter Event B participants (comma separated): ").split(","))

    event_A = {name.strip() for name in event_A}
    event_B = {name.strip() for name in event_B}

    common_participants = event_A & event_B
    all_participants = event_A | event_B
    only_event_A = event_A - event_B

    print("\n=== Event Participation Analysis ===")
    print("Common Participants:", common_participants)
    print("All Participants:", all_participants)
    print("Only Event A Participants:", only_event_A)