from database.database import connect_db
from utils.authentication import hash_password
import sqlite3


def add_student(
    roll_no,
    name,
    gender,
    department,
    semester,
    section,
    email,
    phone
):
    """
    Add a new student and automatically create
    a login account with default profile values.
    The student will complete their profile
    after their first login.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # -----------------------------------
        # Default Student Profile Values
        # -----------------------------------

        previous_percentage = 0.0
        study_hours = 0.0
        sleep_hours = 0.0
        internet_usage = 0.0

        family_support = "Medium"
        class_participation = "Medium"

        # -----------------------------------
        # Insert Student
        # -----------------------------------

        cursor.execute("""
            INSERT INTO students(
                roll_no,
                name,
                gender,
                department,
                semester,
                section,
                email,
                phone,
                previous_percentage,
                study_hours,
                sleep_hours,
                internet_usage,
                family_support,
                class_participation
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            roll_no,
            name,
            gender,
            department,
            semester,
            section,
            email,
            phone,
            previous_percentage,
            study_hours,
            sleep_hours,
            internet_usage,
            family_support,
            class_participation
        ))

        student_id = cursor.lastrowid

        # -----------------------------------
        # Create Student Login
        # -----------------------------------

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

        return (
            True,
            "Student added successfully!\n\n"
            "Default Password: student123"
        )

    except sqlite3.IntegrityError:

        conn.rollback()

        return (
            False,
            "Roll Number or Email already exists."
        )

    except Exception as e:

        conn.rollback()

        return (
            False,
            str(e)
        )

    finally:

        conn.close()



def get_all_students():
    """
    Retrieve all students.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id,
            roll_no,
            name,
            gender,
            department,
            semester,
            section,
            email,
            phone,
            previous_percentage,
            study_hours,
            sleep_hours,
            internet_usage,
            family_support,
            class_participation
        FROM students
        ORDER BY student_id
    """)

    students = cursor.fetchall()

    conn.close()

    return students


def get_student_by_id(student_id):
    """
    Retrieve one student.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id,
            roll_no,
            name,
            gender,
            department,
            semester,
            section,
            email,
            phone,
            previous_percentage,
            study_hours,
            sleep_hours,
            internet_usage,
            family_support,
            class_participation
        FROM students
        WHERE student_id = ?
    """, (student_id,))

    student = cursor.fetchone()

    conn.close()

    return student


def update_student(
    student_id,
    roll_no,
    name,
    gender,
    department,
    semester,
    section,
    email,
    phone,
    previous_percentage,
    study_hours,
    sleep_hours,
    internet_usage,
    family_support,
    class_participation
):
    """
    Update student details.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            UPDATE students
            SET
                roll_no = ?,
                name = ?,
                gender = ?,
                department = ?,
                semester = ?,
                section = ?,
                email = ?,
                phone = ?,
                previous_percentage = ?,
                study_hours = ?,
                sleep_hours = ?,
                internet_usage = ?,
                family_support = ?,
                class_participation = ?
            WHERE student_id = ?
        """, (
            roll_no,
            name,
            gender,
            department,
            semester,
            section,
            email,
            phone,
            previous_percentage,
            study_hours,
            sleep_hours,
            internet_usage,
            family_support,
            class_participation,
            student_id
        ))

        conn.commit()

        return True, "Student updated successfully!"

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()


def delete_student(student_id):
    """
    Delete a student.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:

            return True, "Student deleted successfully!"

        return False, "Student not found."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()


def get_total_students():
    """
    Return total number of students.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM students
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total

    return total
def get_student_profile(student_id):
    """
    Return the logged-in student's profile.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        student_id,
        name,
        gender,
        email,
        department,
        semester,
        section,
        previous_percentage,
        study_hours,
        sleep_hours,
        internet_usage,
        family_support,
        class_participation
    FROM students
    WHERE student_id = ?
""", (student_id,))

    student = cursor.fetchone()

    conn.close()

    return student


def update_student_profile(
    student_id,
    previous_percentage,
    study_hours,
    sleep_hours,
    internet_usage,
    family_support,
    class_participation
):
    """
    Update the student's academic and lifestyle profile.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            UPDATE students
            SET
                previous_percentage = ?,
                study_hours = ?,
                sleep_hours = ?,
                internet_usage = ?,
                family_support = ?,
                class_participation = ?
            WHERE student_id = ?
        """, (
            previous_percentage,
            study_hours,
            sleep_hours,
            internet_usage,
            family_support,
            class_participation,
            student_id
        ))

        conn.commit()

        return True, "Profile updated successfully!"

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()

def get_students_by_class(
    department,
    semester,
    section
):
    """
    Return students of a specific
    department, semester and section.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT

            student_id,

            roll_no,

            name

        FROM students

        WHERE department = ?

        AND semester = ?

        AND section = ?

        ORDER BY roll_no
    """, (
        department,
        semester,
        section
    ))

    students = cursor.fetchall()

    conn.close()

    return students
def get_students_by_class(
    department,
    semester,
    section
):
    """
    Return students of a specific class.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id,
            roll_no,
            name
        FROM students
        WHERE department = ?
        AND semester = ?
        AND section = ?
        ORDER BY roll_no
    """, (
        department,
        semester,
        section
    ))

    students = cursor.fetchall()

    conn.close()

    return students