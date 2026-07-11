from database.database import connect_db


def save_prediction(
    student_id,
    predicted_marks,
    predicted_grade,
    risk_level,
    recommendation,
    model_used="Best Model"
):

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            INSERT INTO predictions(
                student_id,
                predicted_marks,
                predicted_grade,
                risk_level,
                recommendation,
                model_used
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            predicted_marks,
            predicted_grade,
            risk_level,
            recommendation,
            model_used
        ))

        conn.commit()

        return True

    except Exception as e:

        conn.rollback()

        print(e)

        return False

    finally:

        conn.close()


def get_latest_prediction(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            predicted_marks,
            predicted_grade,
            risk_level,
            recommendation,
            prediction_date
        FROM predictions
        WHERE student_id=?
        ORDER BY prediction_date DESC
        LIMIT 1
    """, (student_id,))

    prediction = cursor.fetchone()

    conn.close()

    return prediction


def get_prediction_history(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            predicted_marks,
            predicted_grade,
            risk_level,
            prediction_date
        FROM predictions
        WHERE student_id=?
        ORDER BY prediction_date DESC
    """, (student_id,))

    history = cursor.fetchall()

    conn.close()

    return history


def get_total_predictions():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM predictions
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total