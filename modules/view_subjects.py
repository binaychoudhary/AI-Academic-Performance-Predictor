import streamlit as st
import pandas as pd

from database.subject_db import get_all_subjects


def show_view_subjects():

    st.header("📚 View Subjects")

    subjects = get_all_subjects()

    if not subjects:
        st.info("No subjects found.")
        return

    df = pd.DataFrame(
        subjects,
        columns=[
            "ID",
            "Subject Code",
            "Subject Name",
            "Department",
            "Semester",
            "Credits"
        ]
    )

    # -----------------------------
    # Search
    # -----------------------------

    search = st.text_input(
        "🔍 Search by Subject Code or Name"
    )

    if search:

        df = df[
            df["Subject Code"].astype(str).str.contains(
                search,
                case=False
            )
            |
            df["Subject Name"].str.contains(
                search,
                case=False
            )
        ]

    # -----------------------------
    # Department Filter
    # -----------------------------

    departments = ["All"] + sorted(
        df["Department"].unique().tolist()
    )

    selected_department = st.selectbox(
        "Department",
        departments
    )

    if selected_department != "All":

        df = df[
            df["Department"] == selected_department
        ]

    # -----------------------------
    # Semester Filter
    # -----------------------------

    semesters = ["All"] + sorted(
        df["Semester"].unique().tolist()
    )

    selected_semester = st.selectbox(
        "Semester",
        semesters
    )

    if selected_semester != "All":

        df = df[
            df["Semester"] == selected_semester
        ]

    # -----------------------------
    # Display Table
    # -----------------------------

    st.dataframe(
        df,
        use_container_width=True
    )

    st.success(
        f"Total Subjects : {len(df)}"
    )