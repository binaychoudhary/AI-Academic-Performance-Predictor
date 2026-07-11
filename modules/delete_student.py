import streamlit as st

import database.student_db as student_db

print("Module File:", student_db.__file__)
print("Functions:", dir(student_db))

def show_delete_student():

    st.header("🗑️ Delete Student")

    students = student_db.get_all_students()

    if len(students) == 0:
        st.warning("No students available.")
        return

    student_options = {}

    for student in students:
        student_options[f"{student[1]} - {student[2]}"] = student[0]

    selected = st.selectbox(
        "Select Student",
        list(student_options.keys())
    )

    if st.button("Delete Student"):

        student_id = student_options[selected]

        success, message = student_db.delete_student(student_id)
        if success:
            st.success(message)
            #st.rerun()
        else:
            st.error(message)
        