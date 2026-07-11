import sqlite3

from database.database import connect_db
from utils.authentication import hash_password

def create_default_teacher():
    """
    Create a default teacher account for testing.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:
        # Check if teacher already exists
        cursor.execute(
            "SELECT teacher_id FROM teachers WHERE email = ?",
            ("teacher@example.com",)
        )

        teacher = cursor.fetchone()

        if teacher:
            print("Default teacher already exists.")
            return

        # Insert teacher information
        cursor.execute("""
            INSERT INTO teachers (
                name,
                department,
                email,
                phone,
                designation
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            "Admin Teacher",
            "AI & ML",
            "teacher@example.com",
            "9876543210",
            "Assistant Professor"
        ))

        teacher_id = cursor.lastrowid

        # Insert login account
        cursor.execute("""
            INSERT INTO users (
                email,
                password,
                role,
                reference_id
            )
            VALUES (?, ?, ?, ?)
        """, (
            "teacher@example.com",
            hash_password("teacher123"),
            "teacher",
            teacher_id
        ))

        conn.commit()

        print("Default teacher created successfully!")


    except sqlite3.Error as error:
        print("Database Error:", error)

    finally:
        conn.close()
from utils.authentication import verify_password


def login_teacher(email, password):
    """
    Verify teacher login credentials.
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
            AND role = 'teacher'
        """, (email,))

        user = cursor.fetchone()

        if user is None:
            return None

        user_id, stored_password, teacher_id = user

        if verify_password(password, stored_password):
            return {
                "user_id": user_id,
                "teacher_id": teacher_id
            }

        return None

    finally:
        conn.close()
            
if __name__ == "__main__":
    print("Running teacher_db.py...")
    create_default_teacher()

if __name__ == "__main__":
    teacher = login_teacher(
        "teacher@example.com",
        "teacher123"
    )

    print(teacher)
def get_all_teachers():
    """
    Return all teachers.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            teacher_id,
            name,
            department,
            email,
            phone,
            designation
        FROM teachers
        ORDER BY name
    """)

    teachers = cursor.fetchall()

    conn.close()

    return teachers
def get_teacher_by_id(teacher_id):
    """
    Return one teacher by ID.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            teacher_id,
            name,
            department,
            email,
            phone,
            designation
        FROM teachers
        WHERE teacher_id = ?
    """, (teacher_id,))

    teacher = cursor.fetchone()

    conn.close()

    return teacher
def update_teacher(
    teacher_id,
    name,
    department,
    email,
    phone,
    designation
):
    """
    Update teacher details.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            UPDATE teachers
            SET
                name = ?,
                department = ?,
                email = ?,
                phone = ?,
                designation = ?
            WHERE teacher_id = ?
        """, (
            name,
            department,
            email,
            phone,
            designation,
            teacher_id
        ))

        conn.commit()

        return True, "Teacher updated successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()

def add_teacher(
    name,
    department,
    email,
    phone,
    designation,
    password
):
    """
    Add a new teacher and create login credentials.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # Check if email already exists
        cursor.execute("""
            SELECT teacher_id
            FROM teachers
            WHERE email = ?
        """, (email,))

        if cursor.fetchone():

            return False, "Teacher with this email already exists."

        # Insert into teachers table
        cursor.execute("""
            INSERT INTO teachers (
                name,
                department,
                email,
                phone,
                designation
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            name,
            department,
            email,
            phone,
            designation
        ))

        teacher_id = cursor.lastrowid

        # Create login account
        cursor.execute("""
            INSERT INTO users (
                email,
                password,
                role,
                reference_id
            )
            VALUES (?, ?, ?, ?)
        """, (
            email,
            hash_password(password),
            "teacher",
            teacher_id
        ))

        conn.commit()

        return True, "Teacher added successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()
def delete_teacher(teacher_id):
    """
    Delete teacher and login account.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # Delete login account first
        cursor.execute("""
            DELETE FROM users
            WHERE role = 'teacher'
            AND reference_id = ?
        """, (teacher_id,))

        # Delete teacher
        cursor.execute("""
            DELETE FROM teachers
            WHERE teacher_id = ?
        """, (teacher_id,))

        conn.commit()

        return True, "Teacher deleted successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()
        
def get_total_teachers():
    """
    Return total number of teachers.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM teachers
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total