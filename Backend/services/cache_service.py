import hashlib
import json
from time import time
from typing import Any

from config.settings import settings
from services.metrics_service import record_cache_hit, record_cache_miss

_memory_cache: dict[str, dict[str, Any]] = {}
_redis_disabled_until = 0.0


def cache_key(payload: dict[str, Any]) -> str:
    normalized = json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(normalized).hexdigest()


def _redis_client():
    global _redis_disabled_until
    if time() < _redis_disabled_until:
        return None
    if not settings.redis_url:
        return None
    try:
        import redis

        return redis.Redis.from_url(settings.redis_url, decode_responses=True)
    except Exception:
        _redis_disabled_until = time() + 30
        return None


def get_cached_result(key: str) -> dict[str, Any] | None:
    global _redis_disabled_until
    client = _redis_client()
    if client:
        try:
            value = client.get(key)
            if value:
                record_cache_hit()
                cached = json.loads(value)
                cached["cache_hit"] = True
                return cached
        except Exception:
            _redis_disabled_until = time() + 30
            cached = _memory_cache.get(key)
            if cached:
                record_cache_hit()
                return {**cached, "cache_hit": True}
            record_cache_miss()
            return None
    cached = _memory_cache.get(key)
    if cached:
        record_cache_hit()
        return {**cached, "cache_hit": True}
    record_cache_miss()
    return None


def set_cached_result(key: str, value: dict[str, Any]) -> None:
    global _redis_disabled_until
    client = _redis_client()
    if client:
        try:
            client.setex(key, settings.cache_ttl_seconds, json.dumps(value, default=str))
            return
        except Exception:
            _redis_disabled_until = time() + 30
            pass
    _memory_cache[key] = value
