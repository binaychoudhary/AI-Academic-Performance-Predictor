import streamlit as st

from database.admin_db import admin_login

# ----------------------------------------
# Initialize Session State
# ----------------------------------------

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if "admin_id" not in st.session_state:
    st.session_state.admin_id = None

# ----------------------------------------
# Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title="Admin Login",
    page_icon="👨‍💼",
    layout="centered"
)

# ----------------------------------------
# Already Logged In
# ----------------------------------------

if st.session_state.admin_logged_in:

    st.switch_page("pages/admin.py")

# ----------------------------------------
# Login Form
# ----------------------------------------

st.title("👨‍💼 Admin Login")

with st.form("admin_login_form"):

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    login = st.form_submit_button(
        "Login",
        use_container_width=True
    )

if login:

    admin = admin_login(
        username,
        password
    )

    if admin:

        st.session_state.admin_logged_in = True
        st.session_state.admin_id = admin[0]

        st.success("Login Successful!")

        st.switch_page("pages/admin.py")

    else:

        st.error("Invalid Username or Password")