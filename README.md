# 🎓 AI Academic Performance Predictor & Attendance Management System

An AI-powered web application developed using **Python**, **Streamlit**, **SQLite**, and **Machine Learning** to simplify academic management and predict student performance.

The system provides dedicated portals for **Administrators**, **Teachers**, and **Students**, enabling attendance management, marks management, performance prediction, and personalized academic recommendations.
> **B.Tech Final Year Project**
>
> Punjabi University Centre for Emerging and Innovative Technology (PUCEIT), Mohali
>
> ## 📑 Table of Contents

- Project Overview
- Features
- Technology Stack
- Project Structure
- Machine Learning
- Installation
- Running the Project
- Results
- Future Scope
- Screenshots
- Author
  
## 📖 Project Overview

The AI Academic Performance Predictor & Attendance Management System is an intelligent web-based application that combines academic record management with machine learning techniques to assist educational institutions in monitoring and predicting student performance.

The application allows teachers to record attendance, manage assessment marks, and monitor academic progress. Students can securely access their attendance records, assessment marks, predicted final percentage, expected grade, academic risk level, and personalized recommendations. Administrators manage institutional data through a centralized interface.

The machine learning component analyses academic and behavioural attributes such as attendance percentage, study hours, previous semester performance, assignment marks, and classroom participation to estimate the student's expected final percentage. The trained prediction model provides timely insights that can help identify students who may require additional academic support.

## ✨ Features

### 👨‍💼 Administrator

- Secure Login
- Student Management
- Teacher Management
- Subject Management
- Database Management

### 👨‍🏫 Teacher

- Secure Login
- Attendance Management
- Internal Marks
- Assignment Marks
- Midterm Marks
- Quiz Marks
- Practical Marks
- Student Reports

### 👨‍🎓 Student

- Secure Login
- Attendance History
- Academic Marks
- Predicted Percentage
- Predicted Grade
- Academic Risk Level
- Personalized Recommendations

### 🤖 Machine Learning

- Student Performance Prediction
- Automatic Best Model Selection
- Personalized Academic Suggestions

  ## 💻 Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Web Framework | Streamlit |
| Database | SQLite |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |
| IDE | Visual Studio Code |

## 📂 Project Structure

```text
AI-Academic-Performance-Predictor/
│
├── dataset/
├── database/
├── models/
├── modules/
├── pages/
├── utils/
├── app.py
├── predict.py
├── train_model.py
├── model_evaluation.py
├── requirements.txt
└── README.md
```

## 🤖 Machine Learning Models

The following regression models were implemented and evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### Model Performance

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| **Linear Regression** | **2.61** | **3.04** | **0.8741** |
| Decision Tree | 4.21 | 5.27 | 0.6219 |
| Random Forest | 2.88 | 3.49 | 0.8345 |

**Selected Model:** Linear Regression

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/binaychoudhary/AI-Academic-Performance-Predictor.git
```

Navigate to the project directory:

```bash
cd AI-Academic-Performance-Predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Train the model:

```bash
python train_model.py
```

Start the Streamlit application:

```bash
streamlit run app.py
```

## 📊 Results

The Linear Regression model achieved the highest predictive performance among the evaluated algorithms.

- MAE: **2.61**
- RMSE: **3.04**
- R² Score: **0.8741**

The trained model was deployed using Joblib and integrated into the Streamlit application for real-time prediction.

## 🚀 Future Scope

- Cloud Deployment
- Android Application
- Parent Portal
- Deep Learning Models
- Explainable AI (XAI)
- Face Recognition Attendance
- Learning Management System Integration
- Advanced Analytics Dashboard

  ## 👨‍💻 Author

**Binay Choudhary**

Bachelor of Technology (Computer Science Engineering)

Punjabi University Centre for Emerging and Innovative Technology (PUCEIT)

