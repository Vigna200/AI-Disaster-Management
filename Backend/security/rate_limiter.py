from collections import defaultdict, deque
from time import time

from fastapi import HTTPException, Request

from config.settings import settings

REQUEST_LOG: dict[str, deque[float]] = defaultdict(deque)


def check_rate_limit(request: Request) -> None:
    client = request.client.host if request.client else "unknown"
    now = time()
    bucket = REQUEST_LOG[client]

    while bucket and now - bucket[0] > settings.rate_limit_window_seconds:
        bucket.popleft()

    if len(bucket) >= settings.rate_limit_requests:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    bucket.append(now)

