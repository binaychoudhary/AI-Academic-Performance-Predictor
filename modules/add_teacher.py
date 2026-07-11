import streamlit as st

from database.teacher_db import add_teacher


def show_add_teacher():

    st.header("➕ Add Teacher")

    with st.form("add_teacher_form"):

        name = st.text_input("Teacher Name")

        department = st.selectbox(

            "Department",

            [
                "AI & ML",
                "CSE",
                "IT",
                "ECE",
                "EEE",
                "Mechanical",
                "Civil"
            ]

        )

        email = st.text_input("Email")

        phone = st.text_input("Phone")

        designation = st.text_input("Designation")

        password = st.text_input(

            "Password",

            type="password"

        )

        confirm_password = st.text_input(

            "Confirm Password",

            type="password"

        )

        submit = st.form_submit_button(

            "💾 Add Teacher",

            use_container_width=True

        )

    if submit:

        # --------------------------
        # Validation
        # --------------------------

        if not name or not email or not password:

            st.warning(
                "Please fill all required fields."
            )

            return

        if password != confirm_password:

            st.error(
                "Passwords do not match."
            )

            return

        success, message = add_teacher(

            name,

            department,

            email,

            phone,

            designation,

            password

        )

        if success:

            st.success(message)

            st.balloons()

        else:

            st.error(message)