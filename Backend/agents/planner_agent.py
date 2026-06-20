from typing import Any


def planner_agent(state: dict[str, Any]) -> dict[str, Any]:
    state["plan"] = {
        "steps": [
            "classify disaster and severity",
            "score report trustworthiness",
            "retrieve operational guidance",
            "estimate response resources",
            "validate final response",
        ],
        "mode": "rapid_response",
    }
    return state

