from database.database import connect_db
import sqlite3


def add_subject(
    subject_code,
    subject_name,
    department,
    semester,
    credits
):
    """
    Add a new subject.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            INSERT INTO subjects(
                subject_code,
                subject_name,
                department,
                semester,
                credits
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            subject_code,
            subject_name,
            department,
            semester,
            credits
        ))

        conn.commit()

        return True, "Subject added successfully."

    except sqlite3.IntegrityError:

        conn.rollback()

        return False, "Subject Code already exists."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()


def get_all_subjects():
    """
    Return all subjects.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            subject_id,
            subject_code,
            subject_name,
            department,
            semester,
            credits
        FROM subjects
        ORDER BY semester, subject_code
    """)

    subjects = cursor.fetchall()

    conn.close()

    return subjects


def get_subject_by_id(subject_id):
    """
    Return one subject.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            subject_id,
            subject_code,
            subject_name,
            department,
            semester,
            credits
        FROM subjects
        WHERE subject_id = ?
    """, (subject_id,))

    subject = cursor.fetchone()

    conn.close()

    return subject


def update_subject(
    subject_id,
    subject_code,
    subject_name,
    department,
    semester,
    credits
):
    """
    Update subject details.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            UPDATE subjects
            SET
                subject_code = ?,
                subject_name = ?,
                department = ?,
                semester = ?,
                credits = ?
            WHERE subject_id = ?
        """, (
            subject_code,
            subject_name,
            department,
            semester,
            credits,
            subject_id
        ))

        conn.commit()

        return True, "Subject updated successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()


def delete_subject(subject_id):
    """
    Delete a subject.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            DELETE FROM subjects
            WHERE subject_id = ?
        """, (subject_id,))

        conn.commit()

        if cursor.rowcount > 0:
            return True, "Subject deleted successfully."

        return False, "Subject not found."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()


def get_total_subjects():
    """
    Return total number of subjects.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM subjects
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total