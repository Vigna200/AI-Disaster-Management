# Evaluation Demo Guide

## One-command run

```bash
docker compose up --build
```

Open:

- Frontend: http://localhost:5173
- Backend health: http://localhost:8000/health
- Backend readiness: http://localhost:8000/readiness

The Docker setup starts PostgreSQL, Redis, ChromaDB, FastAPI, Celery worker, and React. Gemini is optional: if `GEMINI_API_KEY` is missing, the system uses rule-based assessment and local RAG guideline files.

## Smooth demo script

1. Open the dashboard and show the event stream status.
2. Go to Report.
3. Submit:

```text
Flood in Chennai affecting 300 people
```

4. Show the AI output:
   - severity
   - fraud score
   - RAG guidelines
   - resource plan
   - critic approval
   - per-agent timings
5. Return to Dashboard and show the live incident update.
6. Submit the same report again and point out the cache behavior.

## If an external service is down

- Gemini down or missing: rule-based assessment and local guideline RAG still work.
- ChromaDB down or empty: local disaster guideline files still work.
- Redis down in local sync mode: in-memory cache still works.
- WebSocket disconnects: frontend reconnects automatically and shows reconnect attempts.

## 30-second LangGraph answer

LangGraph is used because the disaster workflow is not just one LLM call. It is a state-based multi-agent pipeline where each agent reads and modifies a shared state object. That makes the system modular, debuggable, and scalable: we can add a planner, fraud checker, RAG retriever, resource planner, critic, or coordinator without rewriting the whole pipeline. Compared with a linear function chain, LangGraph gives clearer orchestration, better state control, and a more realistic agentic AI architecture.

## What makes the project work end-to-end

- Strict request validation prevents bad input from reaching the agents.
- JWT demo auth works automatically from the frontend.
- The main `/analyze` route works without Celery, Redis, ChromaDB, or Gemini.
- Docker Compose has health checks for service startup order.
- RAG has 25+ local disaster guideline files for credible fallback knowledge.
- The UI has loading, empty, error, reconnect, cache, and timing states.

