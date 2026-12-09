"""SQLite database operations for the Student Management System."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                year TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def validate_student(name, department, year, email):
    if not all(value.strip() for value in (name, department, year, email)):
        raise ValueError("Name, department, year, and email are required.")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please provide a valid email address.")


def add_student(name, department, year, email, phone=""):
    validate_student(name, department, year, email)
    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """INSERT INTO students (name, department, year, email, phone)
                   VALUES (?, ?, ?, ?, ?)""",
                (name.strip(), department.strip(), year.strip(), email.strip().lower(), phone.strip())
            )
            return cursor.lastrowid
    except sqlite3.IntegrityError as exc:
        raise ValueError("A student with this email already exists.") from exc


def get_all_students():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM students ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]


def get_student(student_id):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()
        return dict(row) if row else None


def search_students(term):
    pattern = f"%{term.strip()}%"
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM students
            WHERE name LIKE ? OR department LIKE ? OR email LIKE ? OR CAST(id AS TEXT) LIKE ?
            ORDER BY name
        """, (pattern, pattern, pattern, pattern)).fetchall()
        return [dict(row) for row in rows]


def update_student(student_id, name, department, year, email, phone=""):
    validate_student(name, department, year, email)
    try:
        with get_connection() as connection:
            cursor = connection.execute("""
                UPDATE students
                SET name = ?, department = ?, year = ?, email = ?, phone = ?
                WHERE id = ?
            """, (name.strip(), department.strip(), year.strip(),
                  email.strip().lower(), phone.strip(), student_id))
            if cursor.rowcount == 0:
                raise ValueError("Student not found.")
    except sqlite3.IntegrityError as exc:
        raise ValueError("Another student is already using this email.") from exc


def delete_student(student_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM students WHERE id = ?", (student_id,)
        )
        return cursor.rowcount > 0


initialize_database()
