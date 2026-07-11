import streamlit as st
import pandas as pd

from database.teacher_db import get_all_teachers
from database.subject_db import get_all_subjects
from database.teacher_subject_db import (
    assign_subject,
    get_teacher_subjects,
    remove_subject
)


def show_assign_subject():

    st.header("👨‍🏫 Assign Subjects to Teachers")

    # -----------------------------------
    # Load Teachers
    # -----------------------------------

    teachers = get_all_teachers()

    if not teachers:
        st.info("No teachers found.")
        return

    # -----------------------------------
    # Load Subjects
    # -----------------------------------

    subjects = get_all_subjects()

    if not subjects:
        st.info("No subjects found.")
        return

    # -----------------------------------
    # Teacher Selection
    # -----------------------------------

    teacher_dict = {
        f"{teacher[1]} ({teacher[3]})": teacher[0]
        for teacher in teachers
    }

    selected_teacher = st.selectbox(
        "Select Teacher",
        list(teacher_dict.keys())
    )

    teacher_id = teacher_dict[selected_teacher]

    # -----------------------------------
    # Subject Selection
    # -----------------------------------

    subject_dict = {
        f"{subject[1]} - {subject[2]}": subject
        for subject in subjects
    }

    selected_subject = st.selectbox(
        "Select Subject",
        list(subject_dict.keys())
    )

    subject = subject_dict[selected_subject]

    subject_id = subject[0]
    department = subject[3]
    semester = subject[4]

    # -----------------------------------
    # Section Selection
    # -----------------------------------

    section = st.selectbox(
        "Section",
        ["A", "B"]
    )

    st.info(
        f"""
Department : {department}

Semester : {semester}

Section : {section}
"""
    )

    # -----------------------------------
    # Assign Subject
    # -----------------------------------

    if st.button(
        "✅ Assign Subject",
        use_container_width=True
    ):

        success, message = assign_subject(

            teacher_id,

            subject_id,

            department,

            semester,

            section

        )

        if success:

            st.success(message)

            st.rerun()

        else:

            st.error(message)

    st.divider()

    # -----------------------------------
    # Assigned Subjects
    # -----------------------------------

    st.subheader("Assigned Subjects")

    assigned_subjects = get_teacher_subjects(
        teacher_id
    )

    if assigned_subjects:

        st.metric(
            "Assigned Subjects",
            len(assigned_subjects)
        )

        df = pd.DataFrame(

            assigned_subjects,

            columns=[
                "Subject ID",
                "Code",
                "Subject",
                "Department",
                "Semester",
                "Section",
                "Credits"
            ]

        )

        st.dataframe(
            df,
            use_container_width=True
        )

        st.divider()

        # -----------------------------------
        # Remove Assignment
        # -----------------------------------

        st.subheader("Remove Assignment")

        options = [

            f"{row['Code']} - {row['Subject']} (Section {row['Section']})"

            for _, row in df.iterrows()

        ]

        remove_subject_name = st.selectbox(

            "Assigned Subject",

            options

        )

        selected_row = df.iloc[
            options.index(remove_subject_name)
        ]

        remove_subject_id = selected_row["Subject ID"]

        remove_section = selected_row["Section"]

        if st.button(

            "❌ Remove Assignment",

            use_container_width=True

        ):

            success, message = remove_subject(

                teacher_id,

                remove_subject_id,

                remove_section

            )

            if success:

                st.success(message)

                st.rerun()

            else:

                st.error(message)

    else:

        st.info(
            "No subjects assigned."
        )