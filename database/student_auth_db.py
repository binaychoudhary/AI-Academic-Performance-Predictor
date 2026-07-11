from database.database import connect_db
from utils.authentication import (
    hash_password,
    verify_password
)

import sqlite3


def create_student_login(student_id, email):
    """
    Create a login account for a student.
    Default password: student123
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # Check whether login already exists
        cursor.execute("""
            SELECT user_id
            FROM users
            WHERE email = ?
        """, (email,))

        if cursor.fetchone():

            return False, "Login already exists."

        cursor.execute("""
            INSERT INTO users(
                email,
                password,
                role,
                reference_id
            )
            VALUES (?, ?, ?, ?)
        """, (
            email,
            hash_password("student123"),
            "student",
            student_id
        ))

        conn.commit()

        return True, "Student login created."

    except sqlite3.Error as e:

        return False, str(e)

    finally:

        conn.close()


def login_student(email, password):
    """
    Verify student login.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                user_id,
                password,
                reference_id
            FROM users
            WHERE email = ?
            AND role = 'student'
        """, (email,))

        user = cursor.fetchone()

        if user is None:

            return None

        user_id, stored_password, student_id = user

        if verify_password(
            password,
            stored_password
        ):

            return {

                "user_id": user_id,

                "student_id": student_id

            }

        return None

    finally:

        conn.close()


def create_login_for_existing_students():
    """
    Create login accounts for students
    who do not already have one.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id,
            email
        FROM students
    """)

    students = cursor.fetchall()

    created = 0

    for student_id, email in students:

        cursor.execute("""
            SELECT user_id
            FROM users
            WHERE reference_id = ?
            AND role='student'
        """, (student_id,))

        if cursor.fetchone():

            continue

        cursor.execute("""
            INSERT INTO users(
                email,
                password,
                role,
                reference_id
            )
            VALUES (?, ?, ?, ?)
        """, (

            email,

            hash_password("student123"),

            "student",

            student_id

        ))

        created += 1

    conn.commit()

    conn.close()

    return created


if __name__ == "__main__":

    total = create_login_for_existing_students()

    print(f"{total} student login(s) created.")