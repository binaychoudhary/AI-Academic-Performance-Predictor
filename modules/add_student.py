import streamlit as st

from database.student_db import add_student


def show_add_student():

    st.header("➕ Add Student")

    with st.form("add_student_form"):

        st.subheader("Basic Information")

        roll_no = st.text_input(
            "Roll Number"
        )

        name = st.text_input(
            "Student Name"
        )

        gender = st.selectbox(
            "Gender",
            [
                "Male",
                "Female",
                "Other"
            ]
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
            [
                1, 2, 3, 4,
                5, 6, 7, 8
            ]
        )

        section = st.selectbox(
            "Section",
            [
                "A",
                "B"
            ]
        )

        email = st.text_input(
            "Email"
        )

        phone = st.text_input(
            "Phone"
        )

        st.info(
            "The student will complete their academic profile after logging in for the first time."
        )

        submit = st.form_submit_button(
            "💾 Save Student",
            use_container_width=True
        )

    if submit:

        if not roll_no:

            st.warning(
                "Roll Number is required."
            )

        elif not name:

            st.warning(
                "Student Name is required."
            )

        elif not email:

            st.warning(
                "Email is required."
            )

        else:

            success, message = add_student(

                roll_no,

                name,

                gender,

                department,

                semester,

                section,

                email,

                phone

            )

            if success:

                st.success(message)

                st.balloons()

            else:

                st.error(message)