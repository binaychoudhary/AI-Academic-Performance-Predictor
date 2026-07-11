import streamlit as st

from database.subject_db import (
    get_all_subjects,
    delete_subject
)


def show_delete_subject():

    st.header("🗑 Delete Subject")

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

    st.warning(
        "This action cannot be undone."
    )

    if st.button(
        "🗑 Delete Subject",
        use_container_width=True
    ):

        success, message = delete_subject(
            subject_id
        )

        if success:

            st.success(message)

        else:

            st.error(message)