from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from agents.assessment_agent import assessment_agent
from agents.coordinator_agent import coordinator_agent
from agents.critic_agent import critic_agent
from agents.fraud_agent import fraud_agent
from agents.planner_agent import planner_agent
from agents.rag_agent import rag_agent
from agents.resource_agent import resource_agent
from services.metrics_service import timed_agent


class DisasterState(TypedDict, total=False):
    report: str
    location: str | None
    latitude: float | None
    longitude: float | None
    plan: dict[str, Any]
    assessment: dict[str, Any]
    fraud: dict[str, Any]
    rag_context: list[str]
    rag_guidelines: str
    resource_plan: dict[str, int | str]
    critic: dict[str, Any]
    agent_timings: dict[str, float]
    final_status: str


def build_graph():
    graph = StateGraph(DisasterState)
    graph.add_node("planner_node", timed_agent("planner", planner_agent))
    graph.add_node("assessment_node", timed_agent("assessment", assessment_agent))
    graph.add_node("fraud_node", timed_agent("fraud", fraud_agent))
    graph.add_node("rag_node", timed_agent("rag", rag_agent))
    graph.add_node("resource_node", timed_agent("resource", resource_agent))
    graph.add_node("critic_node", timed_agent("critic", critic_agent))
    graph.add_node("coordinator_node", timed_agent("coordinator", coordinator_agent))

    graph.add_edge(START, "planner_node")
    graph.add_edge("planner_node", "assessment_node")
    graph.add_edge("assessment_node", "fraud_node")
    graph.add_edge("fraud_node", "rag_node")
    graph.add_edge("rag_node", "resource_node")
    graph.add_edge("resource_node", "critic_node")
    graph.add_edge("critic_node", "coordinator_node")
    graph.add_edge("coordinator_node", END)

    return graph.compile()


disaster_graph = build_graph()


def run_disaster_graph(payload: dict[str, Any]) -> DisasterState:
    initial_state: DisasterState = {
        "report": payload["report"],
        "location": payload.get("location"),
        "latitude": payload.get("latitude"),
        "longitude": payload.get("longitude"),
    }
    return disaster_graph.invoke(initial_state)
