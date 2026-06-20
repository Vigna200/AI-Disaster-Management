from typing import Any


def resource_agent(state: dict[str, Any]) -> dict[str, Any]:
    assessment = state["assessment"]
    affected = int(assessment.get("affected_estimate") or 50)
    severity = assessment.get("severity", "medium")
    disaster_type = assessment.get("disaster_type", "general")

    severity_multiplier = {"low": 0.7, "medium": 1.0, "high": 1.6, "critical": 2.2}.get(
        severity, 1.0
    )
    transport_key = "boats_needed" if disaster_type == "flood" else "rescue_vehicles"

    state["resource_plan"] = {
        transport_key: max(1, round((affected / 50) * severity_multiplier)),
        "volunteers": max(5, round((affected / 8) * severity_multiplier)),
        "medical_units": max(1, round((affected / 120) * severity_multiplier)),
        "food_packets": max(25, round(affected * 1.4)),
        "shelter_capacity": max(20, round(affected * 0.35)),
        "priority": "immediate" if severity in {"high", "critical"} else "scheduled",
    }
    return state

