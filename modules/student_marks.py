import streamlit as st
import pandas as pd

from database.marks_db import (
    get_student_marks,
    get_student_average_marks
)


def show_student_marks():

    st.header("📝 My Academic Marks")

    student_id = st.session_state.student_id

    records = get_student_marks(student_id)

    if not records:

        st.info("Marks have not been uploaded yet.")

        return

    # ---------------------------------
    # Subject-wise Marks Table
    # ---------------------------------

    df = pd.DataFrame(

        records,

        columns=[

            "Subject Code",

            "Subject",

            "Internal",

            "Assignment",

            "Midterm",

            "Quiz",

            "Practical",

            "Total"

        ]

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )

    # ---------------------------------
    # Average Performance
    # ---------------------------------

    averages = get_student_average_marks(student_id)

    (
        avg_internal,
        avg_assignment,
        avg_midterm,
        avg_quiz,
        avg_practical,
        avg_total
    ) = averages

    st.divider()

    st.subheader("Overall Performance")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Average Internal",
            f"{avg_internal:.2f}" if avg_internal else "0"
        )

    with col2:

        st.metric(
            "Average Midterm",
            f"{avg_midterm:.2f}" if avg_midterm else "0"
        )

    with col3:

        st.metric(
            "Average Total",
            f"{avg_total:.2f}" if avg_total else "0"
        )

    st.divider()

    st.progress(
        min(
            (avg_total or 0) / 130,
            1.0
        )
    )

    st.caption(
        f"Overall Academic Performance : {avg_total:.2f}/130"
        if avg_total
        else "No marks available."
    )