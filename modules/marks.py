import streamlit as st
import pandas as pd

from database.teacher_subject_db import get_teacher_assignments
from database.student_db import get_students_by_class
from database.marks_db import (
    save_marks,
    get_marks_by_assignment
)


def show_marks():

    st.header("📝 Subject-wise Marks Management")

    # -------------------------------------
    # Logged-in Teacher
    # -------------------------------------

    teacher_id = st.session_state.teacher_id

    assignments = get_teacher_assignments(
        teacher_id
    )

    if not assignments:

        st.warning(
            "No subjects assigned to you."
        )

        return

    # -------------------------------------
    # Subject Selection
    # -------------------------------------

    assignment_dict = {

        f"{a[1]} - {a[2]} | Sem {a[4]} | Section {a[5]}": a

        for a in assignments

    }

    selected_assignment = st.selectbox(

        "Select Subject",

        list(assignment_dict.keys())

    )

    assignment = assignment_dict[selected_assignment]

    assignment_id = assignment[0]

    subject_name = assignment[2]

    department = assignment[3]

    semester = assignment[4]

    section = assignment[5]

    st.info(f"""
Subject : {subject_name}

Department : {department}

Semester : {semester}

Section : {section}
""")

    # -------------------------------------
    # Load Students
    # -------------------------------------

    students = get_students_by_class(

        department,

        semester,

        section

    )

    if not students:

        st.warning(
            "No students found."
        )

        return

    st.success(
        f"{len(students)} Students Loaded"
    )

    # -------------------------------------
    # Existing Marks
    # -------------------------------------

    existing_marks = get_marks_by_assignment(
        assignment_id
    )

    marks_lookup = {

        row[0]: row

        for row in existing_marks

    }

    st.divider()

    st.subheader("Enter Marks")

    marks_data = {}

    with st.form("marks_form"):

        for student in students:

            st.markdown(
                f"### {student[1]} - {student[2]}"
            )

            existing = marks_lookup.get(student[0])

            if existing:

                internal_default = existing[3] or 0.0
                assignment_default = existing[4] or 0.0
                midterm_default = existing[5] or 0.0
                quiz_default = existing[6] or 0.0
                practical_default = existing[7] or 0.0

            else:

                internal_default = 0.0
                assignment_default = 0.0
                midterm_default = 0.0
                quiz_default = 0.0
                practical_default = 0.0

            col1, col2, col3 = st.columns(3)

            with col1:

                internal = st.number_input(
                    "Internal",
                    0.0,
                    30.0,
                    value=float(internal_default),
                    key=f"internal_{student[0]}"
                )

                assignment_marks = st.number_input(
                    "Assignment",
                    0.0,
                    20.0,
                    value=float(assignment_default),
                    key=f"assignment_{student[0]}"
                )

            with col2:

                midterm = st.number_input(
                    "Midterm",
                    0.0,
                    50.0,
                    value=float(midterm_default),
                    key=f"midterm_{student[0]}"
                )

                quiz = st.number_input(
                    "Quiz",
                    0.0,
                    10.0,
                    value=float(quiz_default),
                    key=f"quiz_{student[0]}"
                )

            with col3:

                practical = st.number_input(
                    "Practical",
                    0.0,
                    20.0,
                    value=float(practical_default),
                    key=f"practical_{student[0]}"
                )

                total = (
                    internal +
                    assignment_marks +
                    midterm +
                    quiz +
                    practical
                )

                st.metric(
                    "Total",
                    total
                )

            marks_data[student[0]] = (

                internal,

                assignment_marks,

                midterm,

                quiz,

                practical

            )

            st.divider()

        submit = st.form_submit_button(

            "💾 Save Marks",

            use_container_width=True

        )

    # -------------------------------------
    # Save Marks
    # -------------------------------------

    if submit:

        saved = 0

        for student in students:

            (

                internal,

                assignment_marks,

                midterm,

                quiz,

                practical

            ) = marks_data[student[0]]

            success, message = save_marks(

                assignment_id,

                student[0],

                internal,

                assignment_marks,

                midterm,

                quiz,

                practical

            )

            if success:

                saved += 1

        st.success(

            f"{saved} students' marks saved successfully."

        )

        st.rerun()

    # -------------------------------------
    # View Marks
    # -------------------------------------

    st.divider()

    st.subheader("Saved Marks")

    records = get_marks_by_assignment(
        assignment_id
    )

    if records:

        df = pd.DataFrame(

            records,

            columns=[

                "Student ID",

                "Roll No",

                "Student Name",

                "Internal",

                "Assignment",

                "Midterm",

                "Quiz",

                "Practical",

                "Total"

            ]

        )

        st.dataframe(

            df.drop(columns=["Student ID"]),

            use_container_width=True

        )

    else:

        st.info(
            "No marks uploaded yet."
        )