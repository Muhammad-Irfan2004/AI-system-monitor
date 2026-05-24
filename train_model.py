import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

print("Loading dataset...")

df = pd.read_csv("data/system_activity.csv")

features = df[
    [
        "cpu",
        "memory",
        "processes",
        "bytes_sent",
        "bytes_recv"
    ]
]

print("Training model...")

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(features)

joblib.dump(
    model,
    "models/anomaly_model.pkl"
)

print("Model trained successfully.")