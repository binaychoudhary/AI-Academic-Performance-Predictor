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

    dataset = pd.read_csv("dataset/dataset.csv")

    return dataset


def preprocess(dataset):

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

    target = "Final_Percentage"

    X = dataset[feature_columns].copy()

    y = dataset[target]

    categorical_columns = [

        "Gender",
        "Department",
        "Family_Support",
        "Class_Participation"

    ]

    for column in categorical_columns:

        encoder = LabelEncoder()

        X[column] = encoder.fit_transform(X[column])

    X_train, X_test, y_train, y_test = train_test_split(

        X,
        y,
        test_size=0.20,
        random_state=42

    )

    return X_train, X_test, y_train, y_test


def evaluate():

    dataset = load_dataset()

    X_train, X_test, y_train, y_test = preprocess(dataset)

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

    results = []

    for name, model in models.items():

        model.fit(X_train, y_train)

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

        results.append({

            "Model": name,
            "MAE": round(mae, 2),
            "RMSE": round(rmse, 2),
            "R² Score": round(r2, 4)

        })

    results_df = pd.DataFrame(results)

    print("\n")
    print("=" * 70)
    print("MODEL COMPARISON")
    print("=" * 70)

    print(results_df)

    print("\n")

    best = results_df.loc[
        results_df["R² Score"].idxmax()
    ]

    print("=" * 70)
    print("BEST MODEL")
    print("=" * 70)

    print(best)


if __name__ == "__main__":

    evaluate()