import streamlit as st

from database.teacher_subject_db import (
    get_teacher_subject_count
)

from database.attendance_db import (
    get_total_attendance_records
)

from database.marks_db import (
    get_total_marks_records
)

from modules.my_subjects import show_my_subjects
from modules.attendance import show_attendance
from modules.marks import show_marks
from modules.teacher_change_password import (
    show_teacher_change_password
)


# ----------------------------------
# Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="Teacher Dashboard",
    page_icon="👨‍🏫",
    layout="wide"
)

# ----------------------------------
# Protect Dashboard
# ----------------------------------

if not st.session_state.get("logged_in", False):

    st.warning("⚠️ Please login first.")

    st.stop()

teacher_id = st.session_state.teacher_id

# ----------------------------------
# Sidebar
# ----------------------------------

st.sidebar.title("👨‍🏫 Teacher Panel")

menu = st.sidebar.radio(

    "Navigation",

    [

        "Dashboard",

        "My Subjects",

        "Attendance",

        "Marks",

        "Change Password",

        "Logout"

    ]

)

# ==================================
# Dashboard
# ==================================

if menu == "Dashboard":

    st.title("👨‍🏫 Teacher Dashboard")

    st.success(
        "Welcome to the Teacher Dashboard!"
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(

            "📚 My Subjects",

            get_teacher_subject_count(
                teacher_id
            )

        )

    with col2:

        st.metric(

            "📅 Attendance Records",

            get_total_attendance_records()

        )

    with col3:

        st.metric(

            "📝 Marks Records",

            get_total_marks_records()

        )

    st.divider()

    st.subheader("📢 Instructions")

    st.info("""
### Welcome!

Use the navigation menu on the left to access the available modules.

**Available Modules**

- 📚 My Subjects
- 📅 Attendance
- 📝 Marks
- 🔐 Change Password

**Workflow**

1. View your assigned subjects.
2. Mark attendance for the selected subject.
3. Upload marks for the selected subject.
4. Change your password when needed.

Only subjects assigned to you are available.
""")

# ==================================
# My Subjects
# ==================================

elif menu == "My Subjects":

    show_my_subjects()

# ==================================
# Attendance
# ==================================

elif menu == "Attendance":

    show_attendance()

# ==================================
# Marks
# ==================================

elif menu == "Marks":

    show_marks()

# ==================================
# Change Password
# ==================================

elif menu == "Change Password":

    show_teacher_change_password()

# ==================================
# Logout
# ==================================

elif menu == "Logout":

    st.session_state.clear()

    st.success(
        "Logged out successfully."
    )

    st.switch_page(
        "pages/1_teacher_login.py"
    )