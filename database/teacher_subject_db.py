from database.database import connect_db


def assign_subject(
    teacher_id,
    subject_id,
    department,
    semester,
    section
):
    """
    Assign a subject to a teacher.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # Check if the same assignment already exists
        cursor.execute("""
            SELECT id
            FROM teacher_subjects
            WHERE teacher_id = ?
            AND subject_id = ?
            AND section = ?
        """, (
            teacher_id,
            subject_id,
            section
        ))

        if cursor.fetchone():

            return False, "Subject already assigned to this section."

        # Insert assignment
        cursor.execute("""
            INSERT INTO teacher_subjects(
                teacher_id,
                subject_id,
                department,
                semester,
                section
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            teacher_id,
            subject_id,
            department,
            semester,
            section
        ))

        conn.commit()

        return True, "Subject assigned successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()

def get_teacher_subjects(teacher_id):
    """
    Return all subjects assigned to a teacher.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT

            s.subject_id,

            s.subject_code,

            s.subject_name,

            ts.department,

            ts.semester,

            ts.section,

            s.credits

        FROM teacher_subjects ts

        JOIN subjects s
            ON ts.subject_id = s.subject_id

        WHERE ts.teacher_id = ?

        ORDER BY
            ts.semester,
            s.subject_code,
            ts.section
    """, (teacher_id,))

    subjects = cursor.fetchall()

    conn.close()

    return subjects

def remove_subject(
    teacher_id,
    subject_id,
    section
):
    """
    Remove subject assignment.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            DELETE FROM teacher_subjects
            WHERE teacher_id = ?
            AND subject_id = ?
            AND section = ?
        """, (
            teacher_id,
            subject_id,
            section
        ))

        conn.commit()

        if cursor.rowcount > 0:

            return True, "Assignment removed."

        return False, "Assignment not found."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()

def get_teacher_subject_details(
    teacher_id
):
    """
    Return complete assignments of one teacher.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT

            ts.id,

            s.subject_name,

            ts.department,

            ts.semester,

            ts.section

        FROM teacher_subjects ts

        JOIN subjects s

            ON ts.subject_id = s.subject_id

        WHERE ts.teacher_id = ?

        ORDER BY
            ts.semester,
            s.subject_name,
            ts.section
    """, (teacher_id,))

    assignments = cursor.fetchall()

    conn.close()

    return assignments

def get_teacher_assignments(teacher_id):
    """
    Return all subject assignments of a teacher.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT

            ts.id,

            s.subject_code,

            s.subject_name,

            ts.department,

            ts.semester,

            ts.section

        FROM teacher_subjects ts

        JOIN subjects s

            ON ts.subject_id = s.subject_id

        WHERE ts.teacher_id = ?

        ORDER BY
            ts.semester,
            s.subject_code,
            ts.section
    """, (teacher_id,))

    assignments = cursor.fetchall()

    conn.close()

    return assignments
def get_teacher_subject_count(teacher_id):
    """
    Return total subjects assigned to a teacher.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM teacher_subjects
        WHERE teacher_id = ?
    """, (teacher_id,))

    total = cursor.fetchone()[0]

    conn.close()

    return total