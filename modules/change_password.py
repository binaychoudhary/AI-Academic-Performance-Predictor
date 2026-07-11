import streamlit as st

from database.admin_db import (
    verify_admin_password,
    update_admin_password
)


def show_change_password():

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
        "Confirm Password",
        type="password"
    )

    if st.button(
        "Update Password",
        use_container_width=True
    ):

        admin_id = st.session_state.admin_id

        if not verify_admin_password(
            admin_id,
            current_password
        ):

            st.error("Current password is incorrect.")

            return

        if new_password != confirm_password:

            st.error("Passwords do not match.")

            return

        if len(new_password) < 6:

            st.warning(
                "Password should be at least 6 characters."
            )

            return

        success, message = update_admin_password(
            new_password
        )

        if success:

            st.success(message)

        else:

            st.error(message)