import joblib
import pandas as pd


# ===============================
# Load Saved Files
# ===============================

model = joblib.load("models/best_model.joblib")

label_encoders = joblib.load(
    "models/label_encoders.joblib"
)

feature_columns = joblib.load(
    "models/feature_columns.joblib"
)


# ===============================
# Prediction Function
# ===============================

def predict_performance(

    gender,
    department,
    semester,

    attendance,

    study_hours,
    sleep_hours,
    internet_usage,

    previous_percentage,

    average_internal_marks,
    average_assignment_marks,
    average_midterm_marks,
    average_quiz_marks,
    average_practical_marks,

    family_support,
    class_participation

):

    # ----------------------------------
    # Handle None values
    # ----------------------------------

    attendance = attendance or 0

    study_hours = study_hours or 0

    sleep_hours = sleep_hours or 0

    internet_usage = internet_usage or 0

    previous_percentage = previous_percentage or 0

    average_internal_marks = average_internal_marks or 0

    average_assignment_marks = average_assignment_marks or 0

    average_midterm_marks = average_midterm_marks or 0

    average_quiz_marks = average_quiz_marks or 0

    average_practical_marks = average_practical_marks or 0

    family_support = family_support or "Medium"

    class_participation = class_participation or "Medium"

    # ----------------------------------
    # Create Input Data
    # ----------------------------------

    input_data = pd.DataFrame([{

        "Gender": gender,

        "Department": department,

        "Semester": semester,

        "Attendance_Percentage": attendance,

        "Study_Hours_Per_Day": study_hours,

        "Sleep_Hours_Per_Day": sleep_hours,

        "Internet_Usage_Hours": internet_usage,

        "Previous_Semester_Percentage": previous_percentage,

        # These column names MUST remain unchanged
        # because they match the ML model training.
        "Internal_Marks": average_internal_marks,

        "Assignment_Marks": average_assignment_marks,

        "Midterm_Marks": average_midterm_marks,

        "Quiz_Marks": average_quiz_marks,

        "Practical_Marks": average_practical_marks,

        "Family_Support": family_support,

        "Class_Participation": class_participation

    }])

    # ----------------------------------
    # Encode Categorical Features
    # ----------------------------------

    categorical_columns = [

        "Gender",

        "Department",

        "Family_Support",

        "Class_Participation"

    ]

    for column in categorical_columns:

        encoder = label_encoders[column]

        input_data[column] = encoder.transform(
            input_data[column]
        )

    # ----------------------------------
    # Arrange Feature Order
    # ----------------------------------

    input_data = input_data[feature_columns]

    # ----------------------------------
    # Predict
    # ----------------------------------

    prediction = model.predict(input_data)[0]

    return round(float(prediction), 2)


# ===============================
# Grade
# ===============================

def calculate_grade(predicted_percentage):

    if predicted_percentage >= 85:
        return "A"

    elif predicted_percentage >= 70:
        return "B"

    elif predicted_percentage >= 50:
        return "C"

    else:
        return "D"


# ===============================
# Risk Level
# ===============================

def calculate_risk(predicted_percentage):

    if predicted_percentage >= 85:
        return "Low"

    elif predicted_percentage >= 70:
        return "Medium"

    elif predicted_percentage >= 50:
        return "High"

    else:
        return "Critical"


# ===============================
# Suggestions
# ===============================

def generate_suggestions(

    attendance,

    study_hours,

    sleep_hours,

    predicted_percentage

):

    suggestions = []

    if attendance < 75:

        suggestions.append(
            "Increase attendance above 75%."
        )

    if study_hours < 3:

        suggestions.append(
            "Increase daily study hours."
        )

    if sleep_hours < 7:

        suggestions.append(
            "Maintain 7–8 hours of sleep."
        )

    if predicted_percentage >= 85:

        suggestions.append(
            "Excellent performance. Keep it up!"
        )

    elif predicted_percentage >= 70:

        suggestions.append(
            "Good performance. Focus on consistency."
        )

    elif predicted_percentage >= 50:

        suggestions.append(
            "Improve internal and assignment marks."
        )

    else:

        suggestions.append(
            "Immediate academic attention is recommended."
        )

    return suggestions