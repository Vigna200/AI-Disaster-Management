from pathlib import Path

import joblib
from sklearn.ensemble import RandomForestClassifier


def train_demo_model():
    # Demo features: report_length, has_location, severity_level
    x = [
        [80, 1, 1],
        [120, 1, 2],
        [24, 0, 3],
        [18, 0, 1],
        [200, 1, 3],
        [42, 0, 2],
    ]
    y = [0, 0, 1, 1, 0, 1]
    model = RandomForestClassifier(n_estimators=40, random_state=42)
    model.fit(x, y)
    Path("models").mkdir(exist_ok=True)
    joblib.dump(model, "models/fraud_model.pkl")


if __name__ == "__main__":
    train_demo_model()

