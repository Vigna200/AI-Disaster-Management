from collections import Counter, defaultdict, deque
from time import perf_counter
from typing import Any, Callable

cache_metrics = Counter({"hits": 0, "misses": 0})
agent_timings: dict[str, deque[float]] = defaultdict(lambda: deque(maxlen=100))


def record_cache_hit() -> None:
    cache_metrics["hits"] += 1


def record_cache_miss() -> None:
    cache_metrics["misses"] += 1


def timed_agent(name: str, agent: Callable[[dict[str, Any]], dict[str, Any]]):
    def wrapper(state: dict[str, Any]) -> dict[str, Any]:
        start = perf_counter()
        next_state = agent(state)
        duration_ms = round((perf_counter() - start) * 1000, 2)
        agent_timings[name].append(duration_ms)
        timings = next_state.setdefault("agent_timings", {})
        timings[name] = duration_ms
        return next_state

    return wrapper


def metrics_snapshot() -> dict[str, Any]:
    total_cache = cache_metrics["hits"] + cache_metrics["misses"]
    return {
        "cache": {
            **dict(cache_metrics),
            "hit_rate": round(cache_metrics["hits"] / total_cache, 3) if total_cache else 0,
        },
        "agents": {
            name: {
                "last_ms": values[-1],
                "avg_ms": round(sum(values) / len(values), 2),
                "samples": len(values),
            }
            for name, values in agent_timings.items()
            if values
        },
    }
