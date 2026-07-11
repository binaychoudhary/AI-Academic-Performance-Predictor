from database.database import connect_db


def admin_login(username, password):
    """
    Verify admin login.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT admin_id
        FROM admins
        WHERE username = ?
        AND password = ?
    """, (
        username,
        password
    ))

    admin = cursor.fetchone()

    conn.close()

    return admin


def update_admin_password(new_password):
    """
    Update admin password.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            UPDATE admins
            SET password = ?
            WHERE admin_id = 1
        """, (new_password,))

        conn.commit()

        return True, "Password updated successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()
def verify_admin_password(admin_id, password):
    """
    Verify current admin password.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT admin_id
        FROM admins
        WHERE admin_id = ?
        AND password = ?
    """, (
        admin_id,
        password
    ))

    admin = cursor.fetchone()

    conn.close()

    return admin