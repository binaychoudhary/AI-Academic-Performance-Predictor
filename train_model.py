import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


def load_dataset():
    """
    Load the dataset.
    """

    dataset = pd.read_csv("dataset/dataset.csv")

    print("=" * 60)
    print("DATASET LOADED SUCCESSFULLY")
    print("=" * 60)

    return dataset


def preprocess_data(dataset):
    """
    Prepare dataset for Machine Learning.
    """

    feature_columns = [

        "Gender",
        "Department",
        "Semester",
        "Attendance_Percentage",
        "Study_Hours_Per_Day",
        "Sleep_Hours_Per_Day",
        "Internet_Usage_Hours",
        "Previous_Semester_Percentage",
        "Internal_Marks",
        "Assignment_Marks",
        "Midterm_Marks",
        "Quiz_Marks",
        "Practical_Marks",
        "Family_Support",
        "Class_Participation"

    ]

    target_column = "Final_Percentage"

    X = dataset[feature_columns].copy()
    y = dataset[target_column]

    label_encoders = {}

    categorical_columns = [

        "Gender",
        "Department",
        "Family_Support",
        "Class_Participation"

    ]

    for column in categorical_columns:

        encoder = LabelEncoder()

        X[column] = encoder.fit_transform(X[column])

        label_encoders[column] = encoder

    X_train, X_test, y_train, y_test = train_test_split(

        X,
        y,
        test_size=0.20,
        random_state=42

    )

    return (
        X_train,
        X_test,
        y_train,
        y_test,
        label_encoders,
        feature_columns,
        target_column
    )


def evaluate_model(model, X_test, y_test):
    """
    Evaluate a trained model.
    """

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    return mae, rmse, r2


def main():

    dataset = load_dataset()

    (
        X_train,
        X_test,
        y_train,
        y_test,
        label_encoders,
        feature_columns,
        target_column
    ) = preprocess_data(dataset)

    models = {

        "Linear Regression": LinearRegression(),

        "Decision Tree": DecisionTreeRegressor(
            random_state=42
        ),

        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

    }

    best_model = None
    best_score = -1

    print("\n")
    print("=" * 70)
    print("MODEL PERFORMANCE")
    print("=" * 70)

    for name, model in models.items():

        model.fit(
            X_train,
            y_train
        )

        mae, rmse, r2 = evaluate_model(
            model,
            X_test,
            y_test
        )

        print(f"\n{name}")
        print(f"MAE  : {mae:.2f}")
        print(f"RMSE : {rmse:.2f}")
        print(f"R²   : {r2:.4f}")

        if r2 > best_score:

            best_score = r2
            best_model = model

    os.makedirs("models", exist_ok=True)

    joblib.dump(
        best_model,
        "models/best_model.joblib"
    )

    joblib.dump(
        label_encoders,
        "models/label_encoders.joblib"
    )

    joblib.dump(
        feature_columns,
        "models/feature_columns.joblib"
    )

    joblib.dump(
        target_column,
        "models/target_column.joblib"
    )

    print("\n")
    print("=" * 70)
    print("BEST MODEL SAVED SUCCESSFULLY")
    print("=" * 70)

    print("Saved Files:")
    print("✔ best_model.joblib")
    print("✔ label_encoders.joblib")
    print("✔ feature_columns.joblib")
    print("✔ target_column.joblib")


if __name__ == "__main__":
    main()