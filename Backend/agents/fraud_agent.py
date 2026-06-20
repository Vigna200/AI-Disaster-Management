from typing import Any

from ml.fraud_model import score_report_fraud


def fraud_agent(state: dict[str, Any]) -> dict[str, Any]:
    fraud = score_report_fraud(
        report=state["report"],
        location=state.get("location"),
        severity=state["assessment"].get("severity", "unknown"),
    )
    state["fraud"] = fraud
    return state

