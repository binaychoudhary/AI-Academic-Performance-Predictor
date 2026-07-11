import streamlit as st

from database.user_db import (
    verify_user_password,
    update_user_password
)


def show_student_change_password():

    st.header("🔐 Change Password")

    current_password = st.text_input(
        "Current Password",
        type="password"
    )

    new_password = st.text_input(
        "New Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm New Password",
        type="password"
    )

    if st.button(
        "Update Password",
        use_container_width=True
    ):

        user_id = st.session_state.student_user_id

        if not verify_user_password(
            user_id,
            current_password
        ):

            st.error(
                "Current password is incorrect."
            )

            return

        if new_password != confirm_password:

            st.error(
                "Passwords do not match."
            )

            return

        if len(new_password) < 6:

            st.warning(
                "Password must be at least 6 characters."
            )

            return

        success, message = update_user_password(

            user_id,

            new_password

        )

        if success:

            st.success(message)

        else:

            st.error(message)