import streamlit as st

from database.teacher_subject_db import get_teacher_assignments
from database.student_db import get_students_by_class
from database.attendance_db import mark_attendance


def show_attendance():

    st.header("📅 Subject-wise Attendance")

    # -----------------------------
    # Logged-in Teacher
    # -----------------------------

    teacher_id = st.session_state.teacher_id

    assignments = get_teacher_assignments(
        teacher_id
    )

    if not assignments:

        st.warning(
            "No subjects assigned to you."
        )

        return

    # -----------------------------
    # Select Subject
    # -----------------------------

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

    subject_code = assignment[1]

    subject_name = assignment[2]

    department = assignment[3]

    semester = assignment[4]

    section = assignment[5]

    # -----------------------------
    # Subject Information
    # -----------------------------

    st.info(f"""
Subject : {subject_name}

Department : {department}

Semester : {semester}

Section : {section}
""")

    # -----------------------------
    # Load Students
    # -----------------------------

    students = get_students_by_class(

        department,

        semester,

        section

    )

    if not students:

        st.warning(
            "No students found for this class."
        )

        return

    st.success(
        f"{len(students)} Students Loaded"
    )

    st.divider()

    # -----------------------------
    # Attendance Form
    # -----------------------------

    attendance = {}

    with st.form("attendance_form"):

        attendance_date = st.date_input(
            "Attendance Date"
        )

        st.subheader("Mark Attendance")

        for student in students:

            attendance[student[0]] = st.radio(

                f"{student[1]} - {student[2]}",

                ["Present", "Absent"],

                horizontal=True,

                key=f"attendance_{student[0]}"

            )

        submit = st.form_submit_button(

            "💾 Save Attendance",

            use_container_width=True

        )

    # -----------------------------
    # Save Attendance
    # -----------------------------

    if submit:

        saved = 0
        failed = 0

        for student in students:

            success, message = mark_attendance(

                assignment_id,

                student[0],

                attendance_date,

                attendance[student[0]]

            )

            if success:

                saved += 1

            else:

                failed += 1

        if failed == 0:

            st.success(
                f"✅ {saved} attendance records saved successfully."
            )

        else:

            st.warning(
                f"{saved} records saved, {failed} failed."
            )