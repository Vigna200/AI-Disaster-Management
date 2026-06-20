from typing import Any


def critic_agent(state: dict[str, Any]) -> dict[str, Any]:
    assessment = state.get("assessment", {})
    fraud = state.get("fraud", {})
    resource_plan = state.get("resource_plan", {})

    issues = []
    if not assessment.get("disaster_type"):
        issues.append("missing disaster type")
    if not assessment.get("severity"):
        issues.append("missing severity")
    if fraud.get("fraud_score", 0) >= 0.55:
        issues.append("report requires manual verification")
    if not resource_plan:
        issues.append("missing resource plan")

    state["critic"] = {
        "approved": not issues,
        "issues": issues,
        "confidence": 0.72 if issues else 0.9,
    }
    return state

