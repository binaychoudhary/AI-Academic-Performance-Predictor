from database.database import connect_db

def mark_attendance(
    assignment_id,
    student_id,
    attendance_date,
    status
):
    """
    Save or update attendance.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT attendance_id
            FROM attendance
            WHERE assignment_id = ?
            AND student_id = ?
            AND attendance_date = ?
        """, (
            assignment_id,
            student_id,
            attendance_date
        ))

        record = cursor.fetchone()

        if record:

            cursor.execute("""
                UPDATE attendance
                SET status = ?
                WHERE assignment_id = ?
                AND student_id = ?
                AND attendance_date = ?
            """, (
                status,
                assignment_id,
                student_id,
                attendance_date
            ))

            message = "Attendance updated."

        else:

            cursor.execute("""
                INSERT INTO attendance(

                    assignment_id,

                    student_id,

                    attendance_date,

                    status

                )
                VALUES (?, ?, ?, ?)
            """, (

                assignment_id,

                student_id,

                attendance_date,

                status

            ))

            message = "Attendance saved."

        conn.commit()

        return True, message

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()

def get_total_attendance_records():
    """
    Return total attendance records.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM attendance")

    total = cursor.fetchone()[0]

    conn.close()

    return total
def get_attendance_by_date(attendance_date):
    """
    Return attendance records for a selected date.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            students.roll_no,
            students.name,
            attendance.status
        FROM attendance
        JOIN students
            ON attendance.student_id = students.student_id
        WHERE attendance.attendance_date = ?
        ORDER BY students.roll_no
    """, (attendance_date,))

    records = cursor.fetchall()

    conn.close()

    return records
def get_attendance_percentage(student_id):
    """
    Calculate attendance percentage for one student.
    """

    conn = connect_db()
    cursor = conn.cursor()

    # Total attendance records
    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE student_id = ?
    """, (student_id,))

    total_classes = cursor.fetchone()[0]

    # Present records
    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE student_id = ?
        AND status = 'Present'
    """, (student_id,))

    present_classes = cursor.fetchone()[0]

    conn.close()

    if total_classes == 0:
        return 0

    percentage = (present_classes / total_classes) * 100

    return round(percentage, 2)
def get_attendance_summary():
    """
    Return attendance summary for all students.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.student_id,
            s.roll_no,
            s.name,

            SUM(
                CASE
                    WHEN a.status='Present' THEN 1
                    ELSE 0
                END
            ) AS present_days,

            SUM(
                CASE
                    WHEN a.status='Absent' THEN 1
                    ELSE 0
                END
            ) AS absent_days,

            COUNT(a.attendance_id) AS total_days

        FROM students s

        LEFT JOIN attendance a
            ON s.student_id = a.student_id

        GROUP BY
            s.student_id,
            s.roll_no,
            s.name

        ORDER BY
            s.roll_no
    """)

    summary = cursor.fetchall()

    conn.close()

    return summary
def get_student_attendance(student_id):
    """
    Return attendance history for one student.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            attendance_date,
            status
        FROM attendance
        WHERE student_id = ?
        ORDER BY attendance_date DESC
    """, (student_id,))

    records = cursor.fetchall()

    conn.close()

    return records
def get_student_attendance_summary(student_id):
    """
    Return attendance summary for one student.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            SUM(
                CASE
                    WHEN status='Present' THEN 1
                    ELSE 0
                END
            ),

            COUNT(*)

        FROM attendance

        WHERE student_id = ?
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    present = result[0] if result[0] else 0
    total = result[1] if result[1] else 0

    if total == 0:

        percentage = 0

    else:

        percentage = round((present / total) * 100, 2)

    return present, total, percentage