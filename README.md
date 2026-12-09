# Student Management System (Python + SQLite)

A beginner-friendly command-line Student Management System built with **Python** and **SQLite**. It helps an administrator maintain student records through a simple menu-driven interface.

## Features

- Add new student records
- View all students
- Search by student ID, name, department, or email
- Update existing student details
- Delete student records with confirmation
- Input validation and duplicate-email protection
- Persistent storage using SQLite (no separate database server required)

## Tech Stack

- Python 3.9+
- SQLite 3 (`sqlite3`, included with Python)

## Project Structure

```text
student-management-system/
├── main.py          # Menu and user interaction
├── database.py      # SQLite connection and CRUD operations
├── students.db      # Created automatically when the app runs
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or newer
- No external Python packages are required.

## Run Locally

1. Download or clone this repository.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use:

   ```bash
   py main.py
   ```

4. Select an option from the menu.

The `students.db` database file is automatically created in the project directory the first time the application runs.

## Database Design

The application uses one table named `students`.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key, auto-incremented |
| name | TEXT | Student's full name |
| department | TEXT | Department or course |
| year | TEXT | Academic year or semester |
| email | TEXT | Unique student email |
| phone | TEXT | Optional phone number |
| created_at | TIMESTAMP | Record creation date and time |

## CRUD Operations

| Operation | Functionality |
|---|---|
| Create | Add a student |
| Read | Display and search student records |
| Update | Edit student information |
| Delete | Remove a student record |

All SQL statements that accept user input use parameterized queries to help prevent SQL injection.

## Example Workflow

1. Start the program.
2. Choose **1** to add a student.
3. Enter the student's name, department, year/semester, email, and optional phone number.
4. Choose **2** to view all records.
5. Use **3**, **4**, or **5** to search, update, or delete records.

## Future Enhancements

- Admin login and role-based access
- Attendance management
- Marks and grade management
- Export student records to CSV or Excel
- Desktop GUI using Tkinter
- Web interface using Flask

## Author

**Your Name**

If you found this project useful, consider giving the repository a star.
