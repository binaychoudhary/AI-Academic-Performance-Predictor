import streamlit as st

from database.teacher_db import login_teacher

# ----------------------------------------
# Initialize Session State
# ----------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "teacher_id" not in st.session_state:
    st.session_state.teacher_id = None

if "user_id" not in st.session_state:
    st.session_state.user_id = None

# ----------------------------------------
# Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title="Teacher Login",
    page_icon="👨‍🏫",
    layout="centered"
)

# ----------------------------------------
# Already Logged In
# ----------------------------------------

if st.session_state.logged_in:

    st.switch_page("pages/3_Teacher_Dashboard.py")

# ----------------------------------------
# Login Form
# ----------------------------------------

st.title("👨‍🏫 Teacher Login")

with st.form("teacher_login"):

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    login_button = st.form_submit_button(
        "Login",
        use_container_width=True
    )

if login_button:

    teacher = login_teacher(
        email,
        password
    )

    if teacher:

        st.session_state.logged_in = True

        st.session_state.teacher_id = teacher["teacher_id"]

        st.session_state.user_id = teacher["user_id"]

        st.success("Login Successful!")

        st.switch_page(
            "pages/3_Teacher_Dashboard.py"
        )

    else:

        st.error("Invalid Email or Password")