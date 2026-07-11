from database.database import connect_db
from utils.authentication import (
    hash_password,
    verify_password
)


def verify_user_password(user_id, password):
    """
    Verify the current password of any user.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT password
        FROM users
        WHERE user_id = ?
    """, (user_id,))

    user = cursor.fetchone()

    conn.close()

    if not user:
        return False

    return verify_password(
        password,
        user[0]
    )


def update_user_password(
    user_id,
    new_password
):
    """
    Update password of any user.
    """

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            UPDATE users
            SET password = ?
            WHERE user_id = ?
        """, (
            hash_password(new_password),
            user_id
        ))

        conn.commit()

        return True, "Password updated successfully."

    except Exception as e:

        conn.rollback()

        return False, str(e)

    finally:

        conn.close()