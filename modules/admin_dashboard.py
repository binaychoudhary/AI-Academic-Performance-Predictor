import streamlit as st

from database.student_db import get_total_students
from database.teacher_db import get_total_teachers
from database.subject_db import get_total_subjects
from database.prediction_db import get_total_predictions


def show_admin_dashboard():

    st.title("👨‍💼 Admin Dashboard")

    st.success("Welcome, Administrator!")

    st.divider()

    # ----------------------------------
    # Dashboard Statistics
    # ----------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "👨‍🎓 Students",
            get_total_students()
        )

    with col2:
        st.metric(
            "👨‍🏫 Teachers",
            get_total_teachers()
        )

    with col3:
        st.metric(
            "📚 Subjects",
            get_total_subjects()
        )

    with col4:
        st.metric(
            "🤖 AI Predictions",
            get_total_predictions()
        )

    st.divider()

    # ----------------------------------
    # System Overview
    # ----------------------------------

    st.subheader("📋 System Overview")

    st.markdown("""
- ✅ Student Management
- ✅ Teacher Management
- ✅ Subject Management
- ✅ Subject Assignment
- ✅ Attendance Management
- ✅ Marks Management
- ✅ AI Performance Prediction
""")

    st.divider()

    # ----------------------------------
    # Admin Instructions
    # ----------------------------------

    st.subheader("📝 Admin Instructions")

    st.info("""
**Recommended Workflow**

1. 👨‍🏫 Add Teachers
2. 📚 Add Subjects
3. 🔗 Assign Subjects to Teachers
4. 👨‍🎓 Add Students
5. 📅 Teachers mark Attendance
6. 📝 Teachers upload Marks
7. 🤖 Students generate AI Predictions
""")

    st.divider()

    st.success("✅ System is ready for use.")