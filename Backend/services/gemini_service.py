import json
from typing import Any

import google.generativeai as genai

from config.settings import settings


def _model():
    if not settings.gemini_api_key:
        return None
    genai.configure(api_key=settings.gemini_api_key)
    return genai.GenerativeModel(settings.gemini_model)


def extract_disaster_assessment(report: str) -> dict[str, Any] | None:
    model = _model()
    if model is None:
        return None

    prompt = f"""
You are an emergency management assessment agent.
Return only valid JSON with keys: disaster_type, severity, affected_estimate.
Severity must be one of low, medium, high, critical.
Report: {report}
"""
    try:
        response = model.generate_content(prompt)
        text = response.text.strip().removeprefix("```json").removesuffix("```").strip()
        return json.loads(text)
    except Exception:
        return None


def generate_rag_answer(query: str, documents: list[str]) -> str:
    fallback = "\n".join(documents[:3])
    model = _model()
    if model is None:
        return fallback

    context = "\n\n".join(documents)
    prompt = f"""
You are a disaster response knowledge agent.
Use the context to provide concise field guidance with evacuation, safety, rescue, and coordination steps.

Question: {query}
Context:
{context}
"""
    try:
        return model.generate_content(prompt).text.strip()
    except Exception:
        return fallback

