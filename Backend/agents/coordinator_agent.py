from typing import Any


def coordinator_agent(state: dict[str, Any]) -> dict[str, Any]:
    critic = state.get("critic", {})
    state["final_status"] = "ready" if critic.get("approved", False) else "needs_review"
    return state

