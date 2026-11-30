import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


PUBLIC_FILE = "Public_Dataset.xlsx"


def time_to_seconds(value):

    if isinstance(value, pd.Timedelta):
        return value.total_seconds()

    if isinstance(value, str) and ":" in value:
        parts = list(map(int, value.split(":")))

        if len(parts) == 2:
            minutes, seconds = parts
            return minutes * 60 + seconds

        if len(parts) == 3:
            hours, minutes, seconds = parts
            return hours * 3600 + minutes * 60 + seconds

    return float(value) * 60


def seconds_to_time(seconds):

    seconds = int(round(seconds))
    minutes = seconds // 60
    remaining_seconds = seconds % 60

    return f"{minutes:02d}:{remaining_seconds:02d}"


def train_and_test(private_data):

    print("\nReading public dataset...")

    public_df = pd.read_excel(
        PUBLIC_FILE,
        engine="openpyxl"
    )

    public_df.columns = public_df.columns.str.strip()

    if "time" not in public_df.columns:
        raise ValueError(
            "The public Excel file must have a column named 'time'."
        )

    public_times = (
        public_df["time"]
        .dropna()
        .apply(time_to_seconds)
        .to_numpy()
    )

    if len(public_times) < 3:
        raise ValueError("Not enough public running times.")

    X_train = np.arange(
        1, len(public_times) + 1
    ).reshape(-1, 1)

    y_train = public_times

    model = make_pipeline(
        PolynomialFeatures(degree=2),
        LinearRegression()
    )

    model.fit(X_train, y_train)

    print("Polynomial Regression trained successfully!")
    print("Public dataset used for training.")

    print("\nReading private dataset...")

    private_df = pd.read_excel(
        private_data,
        engine="openpyxl"
    )

    private_df.columns = (
        private_df.columns.astype(str).str.strip()
    )

    print("Private Excel columns:", private_df.columns.tolist())

    required_columns = [
        "session",
        "elapsed_time_ss"
    ]

    for column in required_columns:
        if column not in private_df.columns:
            raise ValueError(
                f"Missing private dataset column: {column}"
            )

    private_df = private_df[required_columns].dropna()

    sessions = (
        private_df["session"]
        .astype(int)
        .to_numpy()
    )

    actual_times = (
        private_df["elapsed_time_ss"]
        .astype(float)
        .to_numpy()
    )

    if len(sessions) != 8:
        raise ValueError("Expected exactly 8 private sessions.")

    X_test = sessions.reshape(-1, 1)

    predictions = model.predict(X_test)
    predictions = np.round(predictions).astype(int)

    print("\nPREDICTED RUNNING TIMES")

    for session, prediction in zip(sessions, predictions):
        print(
            f"Session {session}: {seconds_to_time(prediction)}"
        )

    print("\nACTUAL RUNNING TIMES")

    for session, actual in zip(sessions, actual_times):
        print(
            f"Session {session}: {seconds_to_time(actual)}"
        )

    mae = mean_absolute_error(actual_times,predictions)
    mse = mean_squared_error(actual_times, predictions)
    r2 = r2_score(actual_times,predictions)

    print("\nMODEL EVALUATION")

    print(f"Mean Absolute Error: {mae:.2f} seconds")
    print(f"Mean Absolute Error: {mae/60:.2f} minutes")
    print(f"Mean Squared Error: {mse:.2f} seconds²")
    print(f"R² score: {r2:.4f}")

    plt.figure(figsize=(10, 6))

    plt.plot(
        sessions,
        predictions,
        marker="o",
        label="Predicted Times"
    )

    plt.plot(
        sessions,
        actual_times,
        marker="s",
        label="Actual Times"
    )

    plt.xlabel("Running Sessions")
    plt.ylabel("Running Time (Seconds)")
    plt.title("Predicted vs Actual Running Times")

    plt.xticks(sessions)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.show()
