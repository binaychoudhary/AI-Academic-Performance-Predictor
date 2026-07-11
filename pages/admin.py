import streamlit as st

from modules.change_password import show_change_password
from modules.add_student import show_add_student
from modules.view_students import show_view_students
from modules.edit_student import show_edit_student
from modules.delete_student import show_delete_student
from modules.add_teacher import show_add_teacher
from modules.view_teachers import show_view_teachers
from modules.edit_teacher import show_edit_teacher
from modules.delete_teacher import show_delete_teacher
from modules.add_subject import show_add_subject
from modules.view_subjects import show_view_subjects
from modules.edit_subject import show_edit_subject
from modules.delete_subject import show_delete_subject
from modules.assign_subject import show_assign_subject
from modules.admin_dashboard import show_admin_dashboard

st.set_page_config(
    page_title="Admin Panel",
    page_icon="👨‍💼",
    layout="wide"
)

# ---------------------------------
# Login Protection
# ---------------------------------

if not st.session_state.get("admin_logged_in", False):

    st.error("Please login first.")

    st.stop()

# ---------------------------------
# Sidebar
# ---------------------------------

st.sidebar.title("👨‍💼 Admin Panel")

menu = st.sidebar.radio(

    "Navigation",

    [

        "📊 Dashboard",

        "👨‍🎓 Students",

        "👨‍🏫 Teachers",

        "📚 Subjects",

        "🔗 Assign Subjects",

        "⚙️ Settings",

        "🚪 Logout"

    ]

)

# ---------------------------------
# Dashboard
# ---------------------------------

if menu == "📊 Dashboard":

    show_admin_dashboard()

# ---------------------------------
# Students
# ---------------------------------

elif menu == "👨‍🎓 Students":

    st.title("👨‍🎓 Student Management")

    action = st.selectbox(

        "Choose Action",

        [

            "Add Student",

            "View Students",

            "Edit Student",

            "Delete Student"

        ]

    )

    if action == "Add Student":

        show_add_student()

    elif action == "View Students":

        show_view_students()

    elif action == "Edit Student":

        show_edit_student()

    elif action == "Delete Student":

        show_delete_student()

# ---------------------------------
# Teachers
# ---------------------------------

elif menu == "👨‍🏫 Teachers":

    st.title("👨‍🏫 Teacher Management")

    action = st.selectbox(

        "Choose Action",

        [

            "Add Teacher",

            "View Teachers",

            "Edit Teacher",

            "Delete Teacher"

        ]

    )

    if action == "Add Teacher":

        show_add_teacher()

    elif action == "View Teachers":

        show_view_teachers()

    elif action == "Edit Teacher":

        show_edit_teacher()

    elif action == "Delete Teacher":

        show_delete_teacher()
# ---------------------------------
# Subjects
# ---------------------------------

elif menu == "📚 Subjects":

    st.title("📚 Subject Management")

    action = st.selectbox(

        "Choose Action",

        [

            "Add Subject",

            "View Subjects",

            "Edit Subject",

            "Delete Subject"

        ]

    )

    if action == "Add Subject":

        show_add_subject()

    elif action == "View Subjects":

        show_view_subjects()

    elif action == "Edit Subject":

        show_edit_subject()

    elif action == "Delete Subject":

        show_delete_subject()

# ---------------------------------
# Assign Subjects
# ---------------------------------

elif menu == "🔗 Assign Subjects":

    show_assign_subject()

# ---------------------------------
# Settings
# ---------------------------------

elif menu == "⚙️ Settings":

    show_change_password()

# ---------------------------------
# Logout
# ---------------------------------

elif menu == "🚪 Logout":

    st.session_state.clear()

    st.switch_page("pages/Admin_Login.py")