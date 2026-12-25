
import sqlite3
from datetime import datetime

# Database location
DATABASE = "attendance/company.db"


# Create the attendance table
def create_attendance_table():

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            employee_name TEXT NOT NULL,
            check_in TEXT,
            check_out TEXT,
            attendance_date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Record employee check-in
def check_in(employee_id, employee_name):

    connection = sqlite3.connect(DATABASE)

    try:
        today = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")

        # Check whether the employee already checked in today
        existing = connection.execute("""
            SELECT id FROM attendance
            WHERE employee_id = ?
            AND attendance_date = ?
        """, (employee_id, today)).fetchone()

        if existing:
            return "Employee has already checked in today."

        # Save check-in information
        connection.execute("""
            INSERT INTO attendance
            (employee_id, employee_name, check_in, attendance_date)
            VALUES (?, ?, ?, ?)
        """, (employee_id, employee_name, current_time, today))

        connection.commit()

        return "Check-in recorded successfully!"

    finally:
        connection.close()


# Record employee check-out
def check_out(employee_id):

    connection = sqlite3.connect(DATABASE)

    try:
        today = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")

        # Find today's attendance record
        existing = connection.execute("""
            SELECT id, check_out FROM attendance
            WHERE employee_id = ?
            AND attendance_date = ?
        """, (employee_id, today)).fetchone()

        if not existing:
            return "No check-in record found."

        if existing[1]:
            return "Employee has already checked out."

        # Update the check-out time
        connection.execute("""
            UPDATE attendance
            SET check_out = ?
            WHERE id = ?
        """, (current_time, existing[0]))

        connection.commit()

        return "Check-out recorded successfully!"

    finally:
        connection.close()


# Get all attendance records
def get_attendance_records():

    connection = sqlite3.connect(DATABASE)

    try:
        records = connection.execute("""
            SELECT employee_id, employee_name,
                   check_in, check_out, attendance_date
            FROM attendance
            ORDER BY attendance_date DESC
        """).fetchall()

        return records

    finally:
        connection.close()


# Create the attendance table when the module loads
create_attendance_table()
