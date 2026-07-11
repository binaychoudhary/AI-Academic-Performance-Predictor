import streamlit as st

from database.student_db import get_student_profile
from database.attendance_db import get_attendance_percentage
from database.marks_db import get_student_average_marks
from database.prediction_db import save_prediction

from predict import (
    predict_performance,
    calculate_grade,
    calculate_risk,
    generate_suggestions
)


def show_student_prediction():

    st.header("🤖 AI Performance Prediction")

    student_id = st.session_state.student_id

    # ----------------------------------
    # Student Profile
    # ----------------------------------

    student = get_student_profile(student_id)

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

    # ----------------------------------
    # Attendance
    # ----------------------------------

    attendance = get_attendance_percentage(student_id)

    # ----------------------------------
    # Average Marks
    # ----------------------------------

    averages = get_student_average_marks(student_id)

    if not averages:

        st.warning(
            "Teacher has not uploaded your marks yet."
        )

        return

    (
        avg_internal,
        avg_assignment,
        avg_midterm,
        avg_quiz,
        avg_practical,
        avg_total
    ) = averages

    # ----------------------------------
    # Handle None values
    # ----------------------------------

    avg_internal = avg_internal or 0
    avg_assignment = avg_assignment or 0
    avg_midterm = avg_midterm or 0
    avg_quiz = avg_quiz or 0
    avg_practical = avg_practical or 0
    
    if (
        previous_percentage <= 0 or
        study_hours <= 0 or
        sleep_hours <= 0 or
        internet_usage <= 0
    ):

        st.warning(
            "Please complete your academic profile before using AI Prediction."
        )

        return

    # ----------------------------------
    # Predict
    # ----------------------------------

    if st.button(
        "🎯 Predict Performance",
        use_container_width=True
    ):

        prediction = predict_performance(

            gender=gender,

            department=department,

            semester=semester,

            attendance=attendance,

            study_hours=study_hours,

            sleep_hours=sleep_hours,

            internet_usage=internet_usage,

            previous_percentage=previous_percentage,

            average_internal_marks=avg_internal,

            average_assignment_marks=avg_assignment,

            average_midterm_marks=avg_midterm,

            average_quiz_marks=avg_quiz,

            average_practical_marks=avg_practical,

            family_support=family_support,

            class_participation=class_participation

        )

        grade = calculate_grade(
            prediction
        )

        risk = calculate_risk(
            prediction
        )

        suggestions = generate_suggestions(

            attendance,

            study_hours,

            sleep_hours,

            prediction

        )

        recommendation = "\n".join(
            suggestions
        )

        save_prediction(

            student_id,

            prediction,

            grade,

            risk,

            recommendation

        )

        st.success(
            "Prediction Completed Successfully!"
        )

        # ----------------------------------
        # Prediction Result
        # ----------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Predicted Percentage",
                f"{prediction:.2f}%"
            )

        with col2:

            st.metric(
                "Predicted Grade",
                grade
            )

        with col3:

            st.metric(
                "Risk Level",
                risk
            )

        # ----------------------------------
        # Academic Inputs
        # ----------------------------------

        st.divider()

        st.subheader("📊 Academic Inputs Used")

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "Attendance",
                f"{attendance:.2f}%"
            )

            st.metric(
                "Average Internal",
                f"{avg_internal:.2f}"
            )

        with c2:

            st.metric(
                "Average Assignment",
                f"{avg_assignment:.2f}"
            )

            st.metric(
                "Average Midterm",
                f"{avg_midterm:.2f}"
            )

        with c3:

            st.metric(
                "Average Quiz",
                f"{avg_quiz:.2f}"
            )

            st.metric(
                "Average Practical",
                f"{avg_practical:.2f}"
            )

        # ----------------------------------
        # Recommendations
        # ----------------------------------

        st.divider()

        st.subheader("💡 Personalized Recommendations")

        for suggestion in suggestions:

            st.success(suggestion)
            st.success(suggestion)