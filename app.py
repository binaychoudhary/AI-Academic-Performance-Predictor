import streamlit as st

from database.database import initialize_database

# Initialize database
initialize_database()

# Configure the page
st.set_page_config(
    page_title="AI Academic Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# Home page
st.title("🎓 AI Academic Performance Predictor")

st.markdown("""
Welcome to the **AI Academic Performance Predictor & Attendance Management System**.

### Features

- 👨‍🏫 Teacher Login
- 🎓 Student Login
- 📅 Attendance Management
- 📝 Marks Management
- 🤖 AI-Based Performance Prediction
- 📊 Interactive Dashboards
- 💡 Personalized Recommendations

Use the navigation menu on the left to access different modules.
""")