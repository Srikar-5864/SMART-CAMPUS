FILENAME = "student_records.txt"


def write_records():
    print("\n=== Enter Student Records ===")

    n = int(input("Enter number of students: "))

    with open(FILENAME, "w") as file:
        file.write("ID,Name,Marks\n")

        for i in range(n):
            print(f"\nStudent {i+1}")
            student_id = input("Enter ID: ")
            name = input("Enter Name: ")
            marks = int(input("Enter Marks: "))

            file.write(f"{student_id},{name},{marks}\n")

    print("\nRecords written successfully to file.")


def read_records():
    print("\n=== Reading Stored Records ===")

    try:
        with open(FILENAME, "r") as file:
            records = file.readlines()

        for record in records:
            print(record.strip())

        return records

    except FileNotFoundError:
        print("File not found!")
        return []


def generate_report():
    print("\n=== Generating Report ===")

    try:
        with open(FILENAME, "r") as file:
            records = file.readlines()

        total_students = 0
        total_marks = 0
        highest_marks = -1
        top_student = ""

        for record in records[1:]:  # skip header
            parts = record.strip().split(",")

            student_id = parts[0]
            name = parts[1]
            marks = int(parts[2])

            total_students += 1
            total_marks += marks

            if marks > highest_marks:
                highest_marks = marks
                top_student = name

        if total_students == 0:
            print("No student data available.")
            return

        average_marks = total_marks / total_students

        print("Total Students:", total_students)
        print("Average Marks:", average_marks)
        print("Top Student:", top_student, "with", highest_marks, "marks")

    except FileNotFoundError:
        print("File not found. Please create records first.")


def run_file_module():
    while True:
        print("\n=== File Management System ===")
        print("1. Write Records")
        print("2. Read Records")
        print("3. Generate Report")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            write_records()

        elif choice == "2":
            read_records()

        elif choice == "3":
            generate_report()

        elif choice == "4":
            break

        else:
            print("Invalid choice")