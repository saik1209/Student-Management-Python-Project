"""Student Management System - command-line application."""

from database import (
    add_student, delete_student, get_all_students,
    get_student, search_students, update_student
)


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_email():
    while True:
        email = input("Email: ").strip()
        if "@" in email and "." in email.split("@")[-1]:
            return email
        print("Please enter a valid email address.")


def add_student_flow():
    print("\n--- Add Student ---")
    name = read_non_empty("Full name: ")
    department = read_non_empty("Department: ")
    year = read_non_empty("Year/Semester: ")
    email = read_email()
    phone = input("Phone (optional): ").strip()

    try:
        student_id = add_student(name, department, year, email, phone)
        print(f"\nStudent added successfully. Student ID: {student_id}")
    except ValueError as exc:
        print(f"\nError: {exc}")


def list_students_flow():
    print("\n--- Student Records ---")
    students = get_all_students()
    if not students:
        print("No student records found.")
        return
    print_table(students)


def print_table(students):
    print("-" * 105)
    print(f"{'ID':<6} {'NAME':<24} {'DEPARTMENT':<20} {'YEAR':<14} {'EMAIL':<28} {'PHONE':<12}")
    print("-" * 105)
    for s in students:
        print(f"{s['id']:<6} {s['name'][:23]:<24} {s['department'][:19]:<20} "
              f"{s['year'][:13]:<14} {s['email'][:27]:<28} {s['phone'][:11]:<12}")
    print("-" * 105)


def search_flow():
    print("\n--- Search Students ---")
    term = read_non_empty("Enter name, department, email, or student ID: ")
    students = search_students(term)
    if students:
        print_table(students)
    else:
        print("No matching students found.")


def update_flow():
    print("\n--- Update Student ---")
    try:
        student_id = int(input("Student ID to update: "))
    except ValueError:
        print("Student ID must be a number.")
        return

    student = get_student(student_id)
    if not student:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    name = input(f"Full name [{student['name']}]: ").strip() or student["name"]
    department = input(f"Department [{student['department']}]: ").strip() or student["department"]
    year = input(f"Year/Semester [{student['year']}]: ").strip() or student["year"]
    email = input(f"Email [{student['email']}]: ").strip() or student["email"]
    phone = input(f"Phone [{student['phone']}]: ").strip() or student["phone"]

    try:
        update_student(student_id, name, department, year, email, phone)
        print("Student details updated successfully.")
    except ValueError as exc:
        print(f"Error: {exc}")


def delete_flow():
    print("\n--- Delete Student ---")
    try:
        student_id = int(input("Student ID to delete: "))
    except ValueError:
        print("Student ID must be a number.")
        return

    student = get_student(student_id)
    if not student:
        print("Student not found.")
        return

    confirm = input(f"Delete record for {student['name']}? (y/n): ").strip().lower()
    if confirm == "y":
        delete_student(student_id)
        print("Student deleted successfully.")
    else:
        print("Delete cancelled.")


def main():
    while True:
        print("""
========================================
       STUDENT MANAGEMENT SYSTEM
========================================
1. Add Student
2. View All Students
3. Search Students
4. Update Student
5. Delete Student
0. Exit
========================================""")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student_flow()
        elif choice == "2":
            list_students_flow()
        elif choice == "3":
            search_flow()
        elif choice == "4":
            update_flow()
        elif choice == "5":
            delete_flow()
        elif choice == "0":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice. Please select 0 to 5.")


if __name__ == "__main__":
    main()
