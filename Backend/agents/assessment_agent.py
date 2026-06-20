from typing import Any

from services.gemini_service import extract_disaster_assessment
from utils.helpers import estimate_people, infer_disaster_type, infer_location, infer_severity


def assessment_agent(state: dict[str, Any]) -> dict[str, Any]:
    report = state["report"]
    assessment = extract_disaster_assessment(report)

    if not assessment:
        affected = estimate_people(report)
        assessment = {
            "disaster_type": infer_disaster_type(report),
            "severity": infer_severity(report, affected),
            "affected_estimate": affected,
        }

    state["assessment"] = assessment
    state["location"] = state.get("location") or infer_location(report)
    return state

