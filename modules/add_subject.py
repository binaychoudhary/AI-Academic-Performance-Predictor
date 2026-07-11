import streamlit as st

from database.subject_db import add_subject


def show_add_subject():

    st.header("📚 Add Subject")

    with st.form("add_subject_form"):

        subject_code = st.text_input(
            "Subject Code"
        )

        subject_name = st.text_input(
            "Subject Name"
        )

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

        semester = st.selectbox(
            "Semester",
            [1, 2, 3, 4, 5, 6, 7, 8]
        )

        credits = st.selectbox(
            "Credits",
            [1, 2, 3, 4, 5]
        )

        submit = st.form_submit_button(
            "💾 Add Subject"
        )

    if submit:

        if not subject_code or not subject_name:

            st.warning(
                "Please fill all required fields."
            )

        else:

            success, message = add_subject(

                subject_code.strip().upper(),

                subject_name.strip(),

                department,

                semester,

                credits

            )

            if success:

                st.success(message)

                st.balloons()

            else:

                st.error(message)