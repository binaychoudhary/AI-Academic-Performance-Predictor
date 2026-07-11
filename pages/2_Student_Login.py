import streamlit as st

from database.student_auth_db import login_student

# ----------------------------------------
# Initialize Session State
# ----------------------------------------

if "student_logged_in" not in st.session_state:
    st.session_state.student_logged_in = False

if "student_id" not in st.session_state:
    st.session_state.student_id = None

if "student_user_id" not in st.session_state:
    st.session_state.student_user_id = None

# ----------------------------------------
# Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title="Student Login",
    page_icon="🎓",
    layout="centered"
)

# ----------------------------------------
# Already Logged In
# ----------------------------------------

if st.session_state.student_logged_in:

    st.switch_page(
        "pages/4_Student_Dashboard.py"
    )

# ----------------------------------------
# Login Form
# ----------------------------------------

st.title("🎓 Student Login")

with st.form("student_login"):

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    login = st.form_submit_button(
        "Login",
        use_container_width=True
    )

if login:

    student = login_student(
        email,
        password
    )

    if student:

        st.session_state.student_logged_in = True

        st.session_state.student_id = student["student_id"]

        st.session_state.student_user_id = student["user_id"]

        st.success("Login Successful!")

        st.switch_page(
            "pages/4_Student_Dashboard.py"
        )

    else:

        st.error("Invalid Email or Password")