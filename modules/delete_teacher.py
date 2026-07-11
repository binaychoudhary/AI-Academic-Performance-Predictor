import streamlit as st

from database.teacher_db import (
    get_all_teachers,
    delete_teacher
)


def show_delete_teacher():

    st.header("🗑 Delete Teacher")

    teachers = get_all_teachers()

    if not teachers:

        st.info("No teachers found.")

        return

    teacher_dict = {

        f"{teacher[1]} ({teacher[3]})": teacher[0]

        for teacher in teachers

    }

    selected_teacher = st.selectbox(

        "Select Teacher",

        list(teacher_dict.keys())

    )

    teacher_id = teacher_dict[selected_teacher]

    st.warning(
        "⚠ This action cannot be undone."
    )

    if st.button(

        "🗑 Delete Teacher",

        use_container_width=True

    ):

        success, message = delete_teacher(
            teacher_id
        )

        if success:

            st.success(message)

            st.rerun()

        else:

            st.error(message)