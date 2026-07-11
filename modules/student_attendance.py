import streamlit as st
import pandas as pd

from database.attendance_db import (
    get_student_attendance,
    get_student_attendance_summary
)


def show_student_attendance():

    st.header("📅 My Attendance")

    student_id = st.session_state.student_id

    present, total, percentage = get_student_attendance_summary(
        student_id
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Present",
            present
        )

    with col2:
        st.metric(
            "Total Classes",
            total
        )

    with col3:
        st.metric(
            "Attendance %",
            f"{percentage}%"
        )

    st.divider()

    attendance = get_student_attendance(
        student_id
    )

    if attendance:

        df = pd.DataFrame(

            attendance,

            columns=[
                "Date",
                "Status"
            ]

        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.info(
            "No attendance records found."
        )