import streamlit as st

from database.student_db import (
    get_student_profile,
    update_student_profile
)


def show_student_profile():

    st.header("👤 My Profile")

    student = get_student_profile(
        st.session_state.student_id
    )

    if not student:

        st.error("Student profile not found.")
        return

    (
        student_id,
        name,
        gender,
        email,
        department,
        semester,
        section,
        previous_percentage,
        study_hours,
        sleep_hours,
        internet_usage,
        family_support,
        class_participation
    ) = student
    
    # ------------------------------------
    # Profile Completion Status
    # ------------------------------------

    profile_complete = (
        previous_percentage > 0 and
        study_hours > 0 and
        sleep_hours > 0 and
        internet_usage > 0
    )

    if profile_complete:

        st.success(
            "✅ Your academic profile is complete."
        )

    else:

        st.warning(
            """
    ⚠️ Please complete your academic profile.

    The AI Prediction module requires:

    • Previous Semester Percentage
    • Study Hours
    • Sleep Hours
    • Internet Usage

    Complete the information below and click **Update Profile**.
    """
        )
    # ------------------------------------
    # Profile Completion Progress
    # ------------------------------------

    completed = 0

    fields = [

        previous_percentage,

        study_hours,

        sleep_hours,

        internet_usage

    ]

    for value in fields:

        if value > 0:

            completed += 1

    progress = completed / len(fields)

    st.progress(progress)

    st.caption(
        f"Profile Completion: {int(progress * 100)}%"
    )

    # ------------------------------------
    # Handle NULL values
    # ------------------------------------

    previous_percentage = (
        previous_percentage
        if previous_percentage is not None
        else 0.0
    )

    study_hours = (
        study_hours
        if study_hours is not None
        else 0.0
    )

    sleep_hours = (
        sleep_hours
        if sleep_hours is not None
        else 0.0
    )

    internet_usage = (
        internet_usage
        if internet_usage is not None
        else 0.0
    )

    family_support = (
        family_support
        if family_support is not None
        else "Medium"
    )

    class_participation = (
        class_participation
        if class_participation is not None
        else "Medium"
    )

    # ------------------------------------
    # Student Information
    # ------------------------------------

    st.subheader("Student Information")

    col1, col2 = st.columns(2)

    with col1:

        st.text_input(
            "Name",
            value=name,
            disabled=True
        )

        st.text_input(
            "Department",
            value=department,
            disabled=True
        )

    with col2:

        st.text_input(
            "Email",
            value=email,
            disabled=True
        )

        st.text_input(
            "Semester",
            value=str(semester),
            disabled=True
        )
        st.text_input(
            "Section",
            value=section,
            disabled=True
        )

    st.divider()

    # ------------------------------------
    # Editable Information
    # ------------------------------------

    st.subheader("Academic & Lifestyle Information")

    with st.form("student_profile_form"):

        previous_percentage = st.number_input(
            "Current CGPA / Previous Semester Percentage",
            min_value=0.0,
            max_value=100.0,
            value=float(previous_percentage),
            step=0.1
        )

        study_hours = st.number_input(
            "Study Hours Per Day",
            min_value=0.0,
            max_value=15.0,
            value=float(study_hours),
            step=0.5
        )

        sleep_hours = st.number_input(
            "Sleep Hours Per Day",
            min_value=0.0,
            max_value=15.0,
            value=float(sleep_hours),
            step=0.5
        )

        internet_usage = st.number_input(
            "Internet Usage (Hours Per Day)",
            min_value=0.0,
            max_value=24.0,
            value=float(internet_usage),
            step=0.5
        )

        family_support = st.selectbox(
            "Family Support",
            ["Low", "Medium", "High"],
            index=[
                "Low",
                "Medium",
                "High"
            ].index(family_support)
        )

        class_participation = st.selectbox(
            "Class Participation",
            ["Low", "Medium", "High"],
            index=[
                "Low",
                "Medium",
                "High"
            ].index(class_participation)
        )

        submit = st.form_submit_button(
            "💾 Update Profile"
        )

    if submit:

        success, message = update_student_profile(

            student_id,

            previous_percentage,

            study_hours,

            sleep_hours,

            internet_usage,

            family_support,

            class_participation

        )

        if success:

            st.success(message)

            st.rerun()

        else:

            st.error(message)