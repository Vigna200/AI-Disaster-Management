from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from db.database import Base


class DisasterReport(Base):
    __tablename__ = "disaster_reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    report: Mapped[str] = mapped_column(Text)
    location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    latitude: Mapped[float | None] = mapped_column(Float, nullable=True)
    longitude: Mapped[float | None] = mapped_column(Float, nullable=True)
    disaster_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
    severity: Mapped[str | None] = mapped_column(String(40), nullable=True)
    affected_estimate: Mapped[int | None] = mapped_column(Integer, nullable=True)
    fraud_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    fraud_status: Mapped[str | None] = mapped_column(String(40), nullable=True)
    rag_guidelines: Mapped[str | None] = mapped_column(Text, nullable=True)
    resource_plan: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

