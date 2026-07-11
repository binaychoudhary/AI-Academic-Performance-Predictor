import streamlit as st
import pandas as pd

from database.student_db import get_all_students


def show_view_students():

    st.header("👨‍🎓 View Students")

    students = get_all_students()

    if not students:
        st.info("No students found.")
        return

    df = pd.DataFrame(
        students,
        columns=[
            "ID",
            "Roll Number",
            "Name",
            "Gender",
            "Department",
            "Semester",
            "Section",
            "Email",
            "Phone",
            "Previous %",
            "Study Hours",
            "Sleep Hours",
            "Internet Usage",
            "Family Support",
            "Class Participation"
        ]
    )

    # ---------------------------------------
    # Teacher should not see Student Profile
    # ---------------------------------------

    df = df.drop(
        columns=[
            "Study Hours",
            "Sleep Hours",
            "Internet Usage",
            "Family Support",
            "Class Participation"
        ]
    )

    # ---------------------------------------
    # Search
    # ---------------------------------------

    search = st.text_input(
        "🔍 Search by Roll Number or Name"
    )

    if search:

        df = df[
            df["Roll Number"].astype(str).str.contains(
                search,
                case=False
            )
            |
            df["Name"].str.contains(
                search,
                case=False
            )
        ]

    # ---------------------------------------
    # Department Filter
    # ---------------------------------------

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

    # ---------------------------------------
    # Semester Filter
    # ---------------------------------------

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

    # ---------------------------------------
    # Display Table
    # ---------------------------------------

    st.dataframe(
        df,
        use_container_width=True
    )

    st.success(
        f"Total Students : {len(df)}"
    )