from typing import Any

from rag.retriever import retrieve_guidelines
from services.gemini_service import generate_rag_answer


def rag_agent(state: dict[str, Any]) -> dict[str, Any]:
    assessment = state["assessment"]
    query = (
        f"{assessment.get('disaster_type')} disaster response for "
        f"{assessment.get('severity')} severity. Report: {state['report']}"
    )
    docs = retrieve_guidelines(query)
    answer = generate_rag_answer(query, docs)

    state["rag_context"] = docs
    state["rag_guidelines"] = answer
    return state

