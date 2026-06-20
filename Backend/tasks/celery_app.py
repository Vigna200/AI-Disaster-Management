from celery import Celery

from config.settings import settings

celery_app = Celery(
    "disaster_response",
    broker=settings.redis_url or "redis://localhost:6379/0",
    backend=settings.redis_url or "redis://localhost:6379/0",
)

celery_app.conf.update(task_track_started=True)

