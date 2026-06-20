import re
from pathlib import Path

import joblib

MODEL_PATH = Path("models/fraud_model.pkl")
SEVERITY_LEVELS = {"low": 0, "medium": 1, "high": 2, "critical": 3}


def _rule_based_score(report: str, location: str | None, severity: str) -> float:
    lowered = report.lower()
    score = 0.08

    if len(report.strip()) < 25:
        score += 0.22
    if not location and not re.search(r"\bin\s+[A-Z][A-Za-z]+", report):
        score += 0.12
    if any(word in lowered for word in ["viral", "forwarded", "rumor", "fake", "prank"]):
        score += 0.28
    if lowered.count("urgent") >= 3 or lowered.count("!!!") >= 1:
        score += 0.12
    if severity == "critical" and not re.search(r"\d+", report):
        score += 0.14

    return min(round(score, 2), 0.95)


def score_report_fraud(report: str, location: str | None, severity: str) -> dict[str, float | str]:
    if MODEL_PATH.exists():
        try:
            model = joblib.load(MODEL_PATH)
            features = [[len(report), int(bool(location)), SEVERITY_LEVELS.get(severity, 1)]]
            fraud_score = float(model.predict_proba(features)[0][1])
        except Exception:
            fraud_score = _rule_based_score(report, location, severity)
    else:
        fraud_score = _rule_based_score(report, location, severity)

    status = "suspicious" if fraud_score >= 0.55 else "review" if fraud_score >= 0.35 else "legit"
    return {"fraud_score": round(fraud_score, 2), "status": status}
