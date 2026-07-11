import streamlit as st

from database.teacher_db import (
    get_all_teachers,
    get_teacher_by_id,
    update_teacher
)


def show_edit_teacher():

    st.header("✏️ Edit Teacher")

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

    teacher = get_teacher_by_id(teacher_id)

    if teacher:

        with st.form("edit_teacher_form"):

            name = st.text_input(
                "Teacher Name",
                value=teacher[1]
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

                index=departments.index(
                    teacher[2]
                )

            )

            email = st.text_input(

                "Email",

                value=teacher[3]

            )

            phone = st.text_input(

                "Phone",

                value=teacher[4]

            )

            designation = st.text_input(

                "Designation",

                value=teacher[5]

            )

            update = st.form_submit_button(

                "💾 Update Teacher"

            )

        if update:

            success, message = update_teacher(

                teacher_id,

                name,

                department,

                email,

                phone,

                designation

            )

            if success:

                st.success(message)

                st.rerun()

            else:

                st.error(message)