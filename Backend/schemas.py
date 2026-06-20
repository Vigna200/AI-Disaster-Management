from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator


class AnalyzeRequest(BaseModel):
    report: str = Field(..., min_length=10, max_length=3000)
    location: str = Field(..., min_length=2, max_length=160)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)

    @field_validator("report")
    @classmethod
    def clean_report(cls, value: str) -> str:
        forbidden = ["<script", "javascript:", "drop table", "delete from"]
        lowered = value.lower()
        if any(token in lowered for token in forbidden):
            raise ValueError("report contains unsafe content")
        return " ".join(value.strip().split())


class AsyncAnalyzeResponse(BaseModel):
    task_id: str
    status: Literal["queued"]


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str


class AnalyzeResponse(BaseModel):
    id: int
    disaster_type: str | None
    severity: str | None
    affected_estimate: int | None
    fraud_score: float | None
    fraud_status: str | None
    rag_guidelines: str | None
    resource_plan: dict[str, Any] | None
    location: str | None
    latitude: float | None
    longitude: float | None
    critic: dict[str, Any] | None = None
    agent_timings: dict[str, float] | None = None
    cache_hit: bool = False
