courses = []
max_courses = 5


def enroll_courses():
    print("\n=== Course Enrollment System ===")

    while True:
        if len(courses) >= max_courses:
            print("Maximum course limit reached!")
            break

        course_name = input("Enter course name (or 'done' to finish): ")

        if course_name.lower() == "done":
            break

        credits = input("Enter credit value: ")

        if not credits.isdigit():
            print("Invalid credit value! Skipping entry...\n")
            continue

        credits = int(credits)

        if credits <= 0:
            print("Credit must be positive! Skipping entry...\n")
            continue

        courses.append((course_name, credits))
        print(f"Course '{course_name}' added successfully.\n")


def view_courses():
    print("\n--- Enrollment Report ---")

    if not courses:
        print("No courses enrolled.")
        return

    for course, credit in courses:
        print(f"Course: {course}, Credits: {credit}")

    print("Total courses enrolled:", len(courses))