import streamlit as st

from database.student_db import (
    get_all_students,
    get_student_by_id,
    update_student
)


def show_edit_student():

    st.header("✏️ Edit Student")

    students = get_all_students()

    if not students:
        st.info("No students found.")
        return

    student_dict = {
        f"{student[1]} - {student[2]}": student[0]
        for student in students
    }

    selected_student = st.selectbox(
        "Select Student",
        list(student_dict.keys())
    )

    student_id = student_dict[selected_student]

    student = get_student_by_id(student_id)

    if student:

        with st.form("edit_student_form"):

            st.subheader("Basic Information")

            roll_no = st.text_input(
                "Roll Number",
                value=student[1]
            )

            name = st.text_input(
                "Student Name",
                value=student[2]
            )

            genders = [
                "Male",
                "Female",
                "Other"
            ]

            gender = st.selectbox(
                "Gender",
                genders,
                index=genders.index(student[3])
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
                index=departments.index(student[4])
            )

            semester = st.selectbox(
                "Semester",
                [1, 2, 3, 4, 5, 6, 7, 8],
                index=student[5] - 1
            )
            section = st.selectbox(
                "Section",
                ["A", "B"],
                index=["A", "B"].index(student[6])
            )

            email = st.text_input(
                "Email",
                value=student[7]
            )

            phone = st.text_input(
                "Phone",
                value=student[8]
            )

            update = st.form_submit_button("💾 Update Student")

        if update:

            success, message = update_student(

            student_id,

            roll_no,
            name,
            gender,
            department,
            semester,
            section,
            email,
            phone,

            # Student Profile fields
            student[9],   # previous_percentage
            student[10],  # study_hours
            student[11],  # sleep_hours
            student[12],  # internet_usage
            student[13],  # family_support
            student[14]   # class_participation

        )