from pathlib import Path
import re

from config.settings import settings

DEFAULT_GUIDELINES = {
    "flood": [
        "Move people to higher ground and away from fast-moving water.",
        "Disconnect electricity in flooded buildings when it is safe.",
        "Deploy boats, ropes, life jackets, drinking water, and temporary shelters.",
    ],
    "earthquake": [
        "Evacuate unsafe buildings and establish open-area shelters.",
        "Prioritize search and rescue, trauma care, and structural safety checks.",
        "Keep roads clear for ambulances, rescue teams, and relief vehicles.",
    ],
    "cyclone": [
        "Move residents to cyclone shelters before landfall where possible.",
        "Secure power lines, trees, roofs, and coastal evacuation routes.",
        "Stage food, water, medical kits, generators, and communication devices.",
    ],
    "general": [
        "Confirm the incident, protect life first, and coordinate with local authorities.",
        "Set up command, triage, evacuation, shelter, supplies, and public communication.",
    ],
}


def _local_document_guidelines(query: str, k: int) -> list[str]:
    data_dir = Path("data/disaster_docs")
    if not data_dir.exists():
        return []

    query_terms = set(re.findall(r"[a-z]{4,}", query.lower()))
    scored_docs = []
    for path in data_dir.glob("**/*.txt"):
        text = path.read_text(encoding="utf-8", errors="ignore").strip()
        terms = set(re.findall(r"[a-z]{4,}", text.lower()))
        score = len(query_terms & terms)
        if score:
            scored_docs.append((score, text))

    scored_docs.sort(key=lambda item: item[0], reverse=True)
    return [text for _, text in scored_docs[:k]]


def retrieve_guidelines(query: str, k: int = 4) -> list[str]:
    persist_dir = Path("vectorstore/chroma_db")
    if settings.gemini_api_key and persist_dir.exists():
        try:
            from langchain_community.vectorstores import Chroma
            from langchain_google_genai import GoogleGenerativeAIEmbeddings

            embeddings = GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=settings.gemini_api_key,
            )
            vectorstore = Chroma(
                persist_directory=str(persist_dir),
                embedding_function=embeddings,
                collection_name=settings.chroma_collection,
            )
            docs = vectorstore.similarity_search(query, k=k)
            if docs:
                return [doc.page_content for doc in docs]
        except Exception:
            pass

    local_docs = _local_document_guidelines(query, k)
    if local_docs:
        return local_docs

    lowered = query.lower()
    for disaster_type, guidelines in DEFAULT_GUIDELINES.items():
        if disaster_type in lowered:
            return guidelines
    return DEFAULT_GUIDELINES["general"]
