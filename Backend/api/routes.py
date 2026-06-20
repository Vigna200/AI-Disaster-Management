import logging

from fastapi import APIRouter, BackgroundTasks, Depends, Request, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session

from agents.graph import run_disaster_graph
from db.database import get_db
from db.models import DisasterReport
from schemas import AnalyzeRequest, AnalyzeResponse, AsyncAnalyzeResponse, LoginRequest, TokenResponse
from security.auth import authenticate_user, create_access_token, require_roles
from security.rate_limiter import check_rate_limit
from services.cache_service import cache_key, get_cached_result, set_cached_result
from services.metrics_service import metrics_snapshot
from services.realtime import manager

router = APIRouter()
logger = logging.getLogger("disaster_api.routes")


def serialize_report(report: DisasterReport, critic: dict | None = None) -> dict:
    return {
        "id": report.id,
        "report": report.report,
        "location": report.location,
        "latitude": report.latitude,
        "longitude": report.longitude,
        "disaster_type": report.disaster_type,
        "severity": report.severity,
        "affected_estimate": report.affected_estimate,
        "fraud_score": report.fraud_score,
        "fraud_status": report.fraud_status,
        "rag_guidelines": report.rag_guidelines,
        "resource_plan": report.resource_plan,
        "created_at": report.created_at.isoformat(),
        "critic": critic,
    }


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/readiness")
def readiness() -> dict[str, object]:
    return {
        "status": "ready",
        "fallbacks": {
            "gemini": "optional; rule-based agents run without it",
            "chroma": "optional; local guideline files are used without it",
            "redis": "optional for sync mode; in-memory cache is used without it",
        },
    }


@router.get("/metrics")
def metrics(user: dict = Depends(require_roles("responder", "admin"))):
    return metrics_snapshot()


@router.post("/auth/login", response_model=TokenResponse)
def login(payload: LoginRequest):
    user = authenticate_user(payload.username, payload.password)
    if not user:
        from fastapi import HTTPException

        raise HTTPException(status_code=401, detail="Invalid username or password")
    token = create_access_token(user["username"], user["role"])
    return {"access_token": token, "role": user["role"]}


@router.get("/auth/demo-token", response_model=TokenResponse)
def demo_token():
    token = create_access_token("citizen", "citizen")
    return {"access_token": token, "role": "citizen"}


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(
    payload: AnalyzeRequest,
    request: Request,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("citizen", "responder", "admin")),
):
    check_rate_limit(request)

    payload_dict = payload.model_dump()
    key = cache_key(payload_dict)
    cached = get_cached_result(key)
    if cached:
        logger.info("cache hit for report from %s", user["username"])
        return cached

    result = run_disaster_graph(payload_dict)

    saved_report = DisasterReport(
        report=payload.report,
        location=payload.location or result.get("location"),
        latitude=payload.latitude,
        longitude=payload.longitude,
        disaster_type=result["assessment"].get("disaster_type"),
        severity=result["assessment"].get("severity"),
        affected_estimate=result["assessment"].get("affected_estimate"),
        fraud_score=result["fraud"].get("fraud_score"),
        fraud_status=result["fraud"].get("status"),
        rag_guidelines=result.get("rag_guidelines"),
        resource_plan=result.get("resource_plan"),
    )
    db.add(saved_report)
    db.commit()
    db.refresh(saved_report)

    response = {
        "id": saved_report.id,
        "disaster_type": result["assessment"].get("disaster_type"),
        "severity": result["assessment"].get("severity"),
        "affected_estimate": result["assessment"].get("affected_estimate"),
        "fraud_score": result["fraud"].get("fraud_score"),
        "fraud_status": result["fraud"].get("status"),
        "rag_guidelines": result.get("rag_guidelines"),
        "resource_plan": result.get("resource_plan"),
        "location": saved_report.location,
        "latitude": saved_report.latitude,
        "longitude": saved_report.longitude,
        "critic": result.get("critic"),
        "agent_timings": result.get("agent_timings"),
        "cache_hit": False,
    }
    set_cached_result(key, response)
    background_tasks.add_task(manager.broadcast, "disaster.created", response)
    return response


@router.post("/analyze/async", response_model=AsyncAnalyzeResponse)
def analyze_async(
    payload: AnalyzeRequest,
    request: Request,
    user: dict = Depends(require_roles("citizen", "responder", "admin")),
):
    check_rate_limit(request)
    try:
        from tasks.analysis_tasks import analyze_disaster_report

        task = analyze_disaster_report.delay(payload.model_dump())
        return {"task_id": task.id, "status": "queued"}
    except Exception:
        from fastapi import HTTPException

        raise HTTPException(status_code=503, detail="Async queue is unavailable")


@router.get("/reports")
def get_reports(
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("citizen", "responder", "admin")),
):
    reports = db.query(DisasterReport).order_by(DisasterReport.created_at.desc()).all()
    return [serialize_report(report) for report in reports]


@router.websocket("/ws/alerts")
async def websocket_alerts(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
