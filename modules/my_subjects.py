import streamlit as st
import pandas as pd

from database.teacher_subject_db import (
    get_teacher_subjects
)


def show_my_subjects():

    st.header("📚 My Subjects")

    teacher_id = st.session_state.teacher_id

    subjects = get_teacher_subjects(
        teacher_id
    )

    if not subjects:

        st.info(
            "No subjects have been assigned yet."
        )

        return

    df = pd.DataFrame(

        subjects,

        columns=[

            "Subject ID",

            "Subject Code",

            "Subject Name",

            "Department",

            "Semester",

            "Section",

            "Credits"

        ]

    )

    st.dataframe(

        df.drop(columns=["Subject ID"]),

        use_container_width=True,

        hide_index=True

    )

    st.success(

        f"Total Subjects Assigned : {len(df)}"

    )