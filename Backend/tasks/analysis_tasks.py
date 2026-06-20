from agents.graph import run_disaster_graph
from tasks.celery_app import celery_app


@celery_app.task(name="analyze_disaster_report")
def analyze_disaster_report(payload: dict):
    return run_disaster_graph(payload)

