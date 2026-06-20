# AI Disaster Response System

A full-stack disaster intelligence platform that analyzes disaster reports with a LangGraph multi-agent workflow, RAG-based response guidance, fraud scoring, live dashboard updates, maps, and analytics.

## What It Can Do

- Accept disaster reports with location and coordinates.
- Detect disaster type, severity, and affected population estimate.
- Score report fraud risk with rule-based logic and optional ML model support.
- Retrieve response guidance from local disaster knowledge documents, with ChromaDB/Gemini support for full RAG.
- Generate a practical resource plan such as boats, volunteers, medical units, food packets, and shelter capacity.
- Validate AI output with a Critic Agent.
- Store analyzed reports in a database.
- Show reports in a React dashboard with charts and Leaflet maps.
- Support JWT-protected endpoints, WebSocket alerts, caching, rate limiting, and agent timing metrics.

## Tech Stack

**Frontend**

- React with Vite
- JavaScript and JSX
- Axios
- React Router DOM
- Leaflet and React Leaflet
- Recharts
- Lucide React
- CSS

**Backend**

- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy
- LangGraph
- LangChain
- Google Gemini API wrapper
- ChromaDB support
- Scikit-learn / Joblib
- Celery
- Redis
- Python-JOSE JWT authentication

**Infrastructure**

- Docker
- Docker Compose
- PostgreSQL
- SQLite local fallback
- Redis
- ChromaDB
- GitHub Actions

## Architecture

```text
React Dashboard
    |
    | Axios + JWT
    v
FastAPI Backend
    |
    | validation, rate limit, cache
    v
LangGraph Multi-Agent Workflow
    |
    | Planner -> Assessment -> Fraud -> RAG -> Resource -> Critic -> Coordinator
    v
Structured Disaster Intelligence Response
    |
    | database save + websocket broadcast
    v
Dashboard, Analytics, Map View
```

## Agent Workflow

The report moves through these agents:

```text
Planner Agent
Assessment Agent
Fraud Detection Agent
RAG Knowledge Agent
Resource Planning Agent
Critic Agent
Coordinator Agent
```

LangGraph is used because the workflow is a state-based multi-agent pipeline where each agent reads and modifies a shared state object. This makes the system modular, debuggable, and easier to extend than a simple linear function chain.

## Example

Request:

```json
{
  "report": "Flood in Chennai affecting 300 people",
  "location": "Chennai",
  "latitude": 13.0827,
  "longitude": 80.2707
}
```

Response:

```json
{
  "disaster_type": "flood",
  "severity": "high",
  "affected_estimate": 300,
  "fraud_score": 0.08,
  "fraud_status": "legit",
  "rag_guidelines": "Move people to higher ground...",
  "resource_plan": {
    "boats_needed": 10,
    "volunteers": 60,
    "medical_units": 4
  },
  "critic": {
    "approved": true,
    "issues": [],
    "confidence": 0.9
  },
  "cache_hit": false
}
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Basic backend health check |
| `GET` | `/readiness` | Shows fallback readiness |
| `GET` | `/metrics` | Cache and agent timing metrics |
| `POST` | `/auth/login` | Login and receive JWT |
| `GET` | `/auth/demo-token` | Demo citizen JWT for frontend |
| `POST` | `/analyze` | Main disaster report analysis |
| `POST` | `/analyze/async` | Queue analysis through Celery |
| `GET` | `/reports` | Fetch stored reports |
| `WS` | `/ws/alerts` | Live disaster alert stream |

## Demo Users

```text
citizen / citizen123
responder / responder123
admin / admin123
```

## Run With Docker

```bash
docker compose up --build
```

Open:

```text
Frontend: http://localhost:5173
Backend:  http://localhost:8000
```

Docker Compose includes:

- Backend API
- Frontend dashboard
- PostgreSQL
- Redis
- ChromaDB
- Celery worker

No `.env` file is required for a basic demo. Set `GEMINI_API_KEY` only when you want live Gemini calls instead of local fallback logic.

## Run Locally Without Docker

Backend:

```bash
cd Backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-local.txt
uvicorn main:app --reload
```

Frontend:

```bash
cd Frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

## Environment Variables

Create `Backend/.env` only if you want custom secrets or real Gemini calls.

```env
GEMINI_API_KEY=your_google_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/disaster_response
CHROMA_HOST=chromadb
CHROMA_PORT=8000
REDIS_URL=redis://redis:6379/0
JWT_SECRET=replace-with-a-long-random-secret
RATE_LIMIT_REQUESTS=30
RATE_LIMIT_WINDOW_SECONDS=60
```

Do not commit real API keys.

## Reliability And Fallbacks

The main `/analyze` flow is designed to keep working even if optional services are unavailable:

- If Gemini is missing, rule-based assessment is used.
- If ChromaDB is unavailable, local disaster guideline files are searched.
- If Redis is unavailable, in-memory caching is used.
- If Celery is unavailable, only `/analyze/async` is affected; `/analyze` still works.
- If WebSocket disconnects, the frontend shows reconnect status and retries.

## Current Verified Status

Verified locally:

- Main `/analyze` flow
- JWT protection on protected endpoints
- Local RAG document retrieval
- Backend WebSocket connection
- In-memory cache fallback
- Frontend production build
- Backend health/readiness endpoints

Configured but not locally verified in this environment:

- Full Docker Compose run
- Redis server caching
- Celery worker job processing
- ChromaDB vector search

## Project Structure

```text
Backend/
  agents/          LangGraph agents and workflow
  api/             FastAPI routes
  config/          App settings
  data/            Local disaster guideline documents
  db/              SQLAlchemy database setup and models
  ml/              Fraud model, training, evaluation
  rag/             RAG loading, chunking, embedding, retrieval
  security/        JWT auth and rate limiting
  services/        Gemini, cache, metrics, realtime services
  tasks/           Celery app and async task

Frontend/
  src/components/  Reusable UI components
  src/pages/       Dashboard, Report, Analytics, Map pages
  src/services/    Axios API layer
  src/styles/      Global CSS
```

## Demo Guide

See [DEMO_GUIDE.md](DEMO_GUIDE.md) for the demo script, fallback explanation, and a concise LangGraph interview answer.

