from student_regestration import add_student, view_students
from course_enrollement import enroll_courses, view_courses
from record_management import add_student_records, event_analysis
from search_sort import run_search_sort
from fee_calculation import run_fee_module
from file_management import run_file_module
from directory_scanner import run_directory_scanner
from performance_analysis import run_performance_analysis


def main():
    while True:
        print("\n====== SMART CAMPUS INFORMATION SYSTEM ======")
        print("1. Student Registration")
        print("2. Course Enrollment")
        print("3. Student Records & Events")
        print("4. Search & Sorting (Student IDs)")
        print("5. Fee Calculation")
        print("6. File Management System")
        print("7. Directory Scanner")
        print("8. Student Performance Analysis")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
            view_students()

        elif choice == "2":
            enroll_courses()
            view_courses()

        elif choice == "3":
            add_student_records()
            event_analysis()

        elif choice == "4":
            run_search_sort()

        elif choice == "5":
            run_fee_module()

        elif choice == "6":
            run_file_module()

        elif choice == "7":
            run_directory_scanner()

        elif choice == "8":
            run_performance_analysis()

        elif choice == "9":
            print("Exiting Smart Campus System...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
