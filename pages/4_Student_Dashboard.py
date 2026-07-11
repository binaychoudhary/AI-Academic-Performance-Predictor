import streamlit as st

from database.attendance_db import get_attendance_percentage
from database.marks_db import get_student_average_marks
from database.prediction_db import get_latest_prediction

from modules.student_profile import show_student_profile
from modules.student_attendance import show_student_attendance
from modules.student_marks import show_student_marks
from modules.student_prediction import show_student_prediction
from modules.student_change_password import (
    show_student_change_password
)

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------------------------
# Protect Dashboard
# --------------------------------------------------

if not st.session_state.get("student_logged_in", False):

    st.warning("⚠ Please login first.")

    st.stop()

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("🎓 Student Panel")

menu = st.sidebar.radio(

    "Navigation",

    [

        "Dashboard",

        "My Profile",

        "Attendance",

        "Marks",

        "AI Prediction",

        "Change Password",

        "Logout"

    ]

)

# --------------------------------------------------
# Dashboard
# --------------------------------------------------

if menu == "Dashboard":

    st.title("🎓 Student Dashboard")

    student_id = st.session_state.student_id

    attendance = get_attendance_percentage(student_id)

    averages = get_student_average_marks(student_id)

    prediction = get_latest_prediction(student_id)

    if averages:
        average_marks = averages[5] or 0
    else:
        average_marks = 0

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📅 Attendance",
            f"{attendance:.2f}%"
        )

    with col2:

        st.metric(
            "📝 Average Marks",
            f"{average_marks:.2f}"
        )

    with col3:

        if prediction:

            st.metric(
                "🤖 Predicted Percentage",
                f"{prediction[0]:.2f}%"
            )

        else:

            st.metric(
                "🤖 Predicted Percentage",
                "Not Generated"
            )

    st.divider()

    if prediction:

        st.subheader("🎯 Latest AI Prediction")

        c1, c2 = st.columns(2)

        with c1:

            st.metric(
                "🎓 Grade",
                prediction[1]
            )

        with c2:

            st.metric(
                "⚠ Risk Level",
                prediction[2]
            )

        st.subheader("💡 Recommendation")

        st.success(
            prediction[3]
        )

        st.caption(
            f"Prediction Date: {prediction[4]}"
        )

    else:

        st.info(
            "Generate an AI prediction to view your performance."
        )

    st.divider()

    st.info("""
Keep your academic profile updated for better AI prediction accuracy.

Recommended Workflow

• Complete your profile.
• Maintain good attendance.
• Check uploaded marks.
• Generate AI prediction.
• Update your password regularly for account security.
""")

# --------------------------------------------------
# My Profile
# --------------------------------------------------

elif menu == "My Profile":

    show_student_profile()

# --------------------------------------------------
# Attendance
# --------------------------------------------------

elif menu == "Attendance":

    show_student_attendance()

# --------------------------------------------------
# Marks
# --------------------------------------------------

elif menu == "Marks":

    show_student_marks()

# --------------------------------------------------
# AI Prediction
# --------------------------------------------------

elif menu == "AI Prediction":

    show_student_prediction()

# --------------------------------------------------
# Change Password
# --------------------------------------------------

elif menu == "Change Password":

    show_student_change_password()

# --------------------------------------------------
# Logout
# --------------------------------------------------

elif menu == "Logout":

    st.session_state.clear()

    st.success(
        "Logged out successfully!"
    )

    st.switch_page(
        "pages/2_student_login.py"
    )