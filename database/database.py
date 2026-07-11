import sqlite3


def connect_db():
    """
    Create a connection to the SQLite database.
    """

    connection = sqlite3.connect("database/school.db")

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_users_table():
    """
    Create the Users table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            reference_id INTEGER
        )
    """)

    conn.commit()
    conn.close()


def create_students_table():
    """
    Create the Students table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            gender TEXT,
            department TEXT NOT NULL,
            semester INTEGER NOT NULL,
            section TEXT DEFAULT 'A',
            email TEXT UNIQUE,
            phone TEXT,

            previous_percentage REAL,
            study_hours REAL,
            sleep_hours REAL,
            internet_usage REAL,
            family_support TEXT,
            class_participation TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # -------------------------------------------------
    # Upgrade existing database (if columns are missing)
    # -------------------------------------------------

    new_columns = [
        ("section", "TEXT DEFAULT 'A'"),
        ("previous_percentage", "REAL"),
        ("study_hours", "REAL"),
        ("sleep_hours", "REAL"),
        ("internet_usage", "REAL"),
        ("family_support", "TEXT"),
        ("class_participation", "TEXT")
    ]

    for column_name, column_type in new_columns:

        try:

            cursor.execute(f"""
                ALTER TABLE students
                ADD COLUMN {column_name} {column_type}
            """)

        except sqlite3.OperationalError:
            # Column already exists
            pass

    conn.commit()
    conn.close()


def create_teachers_table():
    """
    Create the Teachers table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teachers (
            teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            designation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def create_attendance_table():
    """
    Create Attendance table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (

            attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,

            assignment_id INTEGER NOT NULL,

            student_id INTEGER NOT NULL,

            attendance_date DATE NOT NULL,

            status TEXT NOT NULL
                CHECK(status IN ('Present','Absent')),

            FOREIGN KEY (assignment_id)
                REFERENCES teacher_subjects(id)
                ON DELETE CASCADE,

            FOREIGN KEY (student_id)
                REFERENCES students(student_id)
                ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def create_marks_table():
    """
    Create Marks table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS marks (

            marks_id INTEGER PRIMARY KEY AUTOINCREMENT,

            assignment_id INTEGER NOT NULL,

            student_id INTEGER NOT NULL,

            internal_marks REAL,

            assignment_marks REAL,

            midterm_marks REAL,

            quiz_marks REAL,

            practical_marks REAL,

            semester_marks REAL,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (assignment_id)
                REFERENCES teacher_subjects(id)
                ON DELETE CASCADE,

            FOREIGN KEY (student_id)
                REFERENCES students(student_id)
                ON DELETE CASCADE
        )
    """)

    # Upgrade existing database
    try:

        cursor.execute("""
            ALTER TABLE marks
            ADD COLUMN assignment_id INTEGER
        """)

    except:
        pass

    conn.commit()
    conn.close()

def create_predictions_table():
    """
    Create the Predictions table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            predicted_marks REAL NOT NULL,
            predicted_grade TEXT NOT NULL,
            risk_level TEXT NOT NULL,
            recommendation TEXT,
            model_used TEXT,
            prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(student_id)
                ON DELETE CASCADE
                ON UPDATE CASCADE
        )
    """)

    conn.commit()
    conn.close()

def create_subject_table():
    """create subject table"""
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS subjects (

    subject_id INTEGER PRIMARY KEY AUTOINCREMENT,

    subject_code TEXT UNIQUE NOT NULL,

    subject_name TEXT NOT NULL,

    department TEXT NOT NULL,

    semester INTEGER NOT NULL,

    credits INTEGER DEFAULT 4
)""")
    conn.commit()
    conn.close
    
def create_teacher_subject_table():
    """
    Create Teacher-Subject Assignment table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teacher_subjects (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            teacher_id INTEGER NOT NULL,

            subject_id INTEGER NOT NULL,

            department TEXT NOT NULL,

            semester INTEGER NOT NULL,

            section TEXT NOT NULL,

            FOREIGN KEY (teacher_id)
                REFERENCES teachers(teacher_id)
                ON DELETE CASCADE,

            FOREIGN KEY (subject_id)
                REFERENCES subjects(subject_id)
                ON DELETE CASCADE
        )
    """)

    # Upgrade existing database
    new_columns = [
        ("department", "TEXT"),
        ("semester", "INTEGER"),
        ("section", "TEXT DEFAULT 'A'")
    ]

    for column_name, column_type in new_columns:

        try:

            cursor.execute(f"""
                ALTER TABLE teacher_subjects
                ADD COLUMN {column_name} {column_type}
            """)

        except sqlite3.OperationalError:
            pass

    conn.commit()
    conn.close()
    
def create_admins_table():
    """
    Create Admin table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (

            admin_id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    # Insert default admin only once

    cursor.execute("""
        SELECT COUNT(*)
        FROM admins
    """)

    count = cursor.fetchone()[0]

    if count == 0:

        cursor.execute("""
            INSERT INTO admins(
                username,
                password
            )
            VALUES (?, ?)
        """, (
            "admin",
            "admin123"
        ))

    conn.commit()
    conn.close()


def initialize_database():
    """
    Create all database tables.
    """

    create_users_table()
    create_students_table()
    create_teachers_table()
    create_attendance_table()
    create_marks_table()
    create_predictions_table()
    create_teacher_subject_table()
    create_subject_table()
    create_admins_table()

if __name__ == "__main__":

    initialize_database()

    print("Database initialized successfully!")