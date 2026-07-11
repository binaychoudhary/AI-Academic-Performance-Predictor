from database.database import connect_db


def save_marks(
    assignment_id,
    student_id,
    internal_marks,
    assignment_marks,
    midterm_marks,
    quiz_marks,
    practical_marks
):
    """
    Save or update marks for one student
    in one assigned subject.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT marks_id
            FROM marks
            WHERE assignment_id = ?
            AND student_id = ?
        """, (
            assignment_id,
            student_id
        ))

        record = cursor.fetchone()

        semester_marks = (
            internal_marks +
            assignment_marks +
            midterm_marks +
            quiz_marks +
            practical_marks
        )

        if record:

            cursor.execute("""
                UPDATE marks
                SET
                    internal_marks=?,
                    assignment_marks=?,
                    midterm_marks=?,
                    quiz_marks=?,
                    practical_marks=?,
                    semester_marks=?,
                    updated_at=CURRENT_TIMESTAMP

                WHERE assignment_id=?
                AND student_id=?
            """, (

                internal_marks,
                assignment_marks,
                midterm_marks,
                quiz_marks,
                practical_marks,
                semester_marks,

                assignment_id,
                student_id

            ))

            message = "Marks updated successfully."

        else:

            cursor.execute("""
                INSERT INTO marks(

                    assignment_id,

                    student_id,

                    internal_marks,

                    assignment_marks,

                    midterm_marks,

                    quiz_marks,

                    practical_marks,

                    semester_marks

                )

                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (

                assignment_id,

                student_id,

                internal_marks,

                assignment_marks,

                midterm_marks,

                quiz_marks,

                practical_marks,

                semester_marks

            ))

            message = "Marks saved successfully."

        conn.commit()

        return True, message

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()


def get_marks_by_assignment(assignment_id):
    """
    Return all marks for one subject assignment.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            s.student_id,

            s.roll_no,

            s.name,

            m.internal_marks,

            m.assignment_marks,

            m.midterm_marks,

            m.quiz_marks,

            m.practical_marks,

            m.semester_marks

        FROM students s

        LEFT JOIN marks m

            ON s.student_id = m.student_id

            AND m.assignment_id = ?

        ORDER BY s.roll_no

    """, (assignment_id,))

    records = cursor.fetchall()

    conn.close()

    return records


def get_student_marks(student_id):
    """
    Return all subject marks of one student.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            sub.subject_code,

            sub.subject_name,

            m.internal_marks,

            m.assignment_marks,

            m.midterm_marks,

            m.quiz_marks,

            m.practical_marks,

            m.semester_marks

        FROM marks m

        JOIN teacher_subjects ts

            ON m.assignment_id = ts.id

        JOIN subjects sub

            ON ts.subject_id = sub.subject_id

        WHERE m.student_id=?

        ORDER BY sub.subject_code

    """, (student_id,))

    marks = cursor.fetchall()

    conn.close()

    return marks


def get_student_average_marks(student_id):
    """
    Average marks across all subjects.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            AVG(internal_marks),

            AVG(assignment_marks),

            AVG(midterm_marks),

            AVG(quiz_marks),

            AVG(practical_marks),

            AVG(semester_marks)

        FROM marks

        WHERE student_id=?

    """, (student_id,))

    averages = cursor.fetchone()

    conn.close()

    return averages


def get_total_marks_records():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM marks")

    total = cursor.fetchone()[0]

    conn.close()

    return total