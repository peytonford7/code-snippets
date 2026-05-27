# ----------------------------
# Student Grade Tracker
# ----------------------------

# This program lets you add student names and their grades,
# view all students, and calculate the class average.

print("Welcome to the Student Grade Tracker!")

# Start with an empty dictionary to store students and grades
grades = {}

while True:
    print("\nWhat would you like to do?")
    print("1. Add a student's grade")
    print("2. View all students and grades")
    print("3. Calculate class average")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    # Add a new student's grade
    if choice == "1":
        name = input("Enter student name: ")
        grade_input = input("Enter their grade (0-100): ")

        try:
            grade = float(grade_input)
            grades[name] = grade
            print(f"Added {name} with grade {grade}")
        except ValueError:
            print("Invalid grade! Please enter a number between 0 and 100.")

    # View all students and their grades
    elif choice == "2":
        print("\nStudent Grades:")
        if not grades:
            print("No grades recorded yet.")
        else:
            for name, grade in grades.items():
                print(f"{name}: {grade}")

    # Calculate the average grade
    elif choice == "3":
        if not grades:
            print("No grades to average yet!")
        else:
            avg = sum(grades.values()) / len(grades)
            print(f"Class average: {avg:.2f}")

    # Quit the program
    elif choice == "4":
        print("\nGoodbye! Thanks for using the Grade Tracker.")
        break

    else:
        print("Invalid choice! Please select 1–4.")
