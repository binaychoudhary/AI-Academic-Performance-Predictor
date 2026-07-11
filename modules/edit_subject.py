import streamlit as st

from database.subject_db import (
    get_all_subjects,
    get_subject_by_id,
    update_subject
)


def show_edit_subject():

    st.header("✏️ Edit Subject")

    subjects = get_all_subjects()

    if not subjects:
        st.info("No subjects found.")
        return

    subject_dict = {
        f"{subject[1]} - {subject[2]}": subject[0]
        for subject in subjects
    }

    selected_subject = st.selectbox(
        "Select Subject",
        list(subject_dict.keys())
    )

    subject_id = subject_dict[selected_subject]

    subject = get_subject_by_id(subject_id)

    if subject:

        with st.form("edit_subject_form"):

            subject_code = st.text_input(
                "Subject Code",
                value=subject[1]
            )

            subject_name = st.text_input(
                "Subject Name",
                value=subject[2]
            )

            departments = [
                "AI & ML",
                "CSE",
                "IT",
                "ECE",
                "EEE",
                "Mechanical",
                "Civil"
            ]

            department = st.selectbox(
                "Department",
                departments,
                index=departments.index(subject[3])
            )

            semester = st.selectbox(
                "Semester",
                [1,2,3,4,5,6,7,8],
                index=subject[4]-1
            )

            credits = st.selectbox(
                "Credits",
                [1,2,3,4,5],
                index=subject[5]-1
            )

            update = st.form_submit_button(
                "💾 Update Subject"
            )

        if update:

            success, message = update_subject(

                subject_id,

                subject_code,

                subject_name,

                department,

                semester,

                credits

            )

            if success:

                st.success(message)

            else:

                st.error(message)