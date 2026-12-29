"""Weighted weakness scoring and spaced-repetition case selection."""

from __future__ import annotations

import math
import random
from datetime import datetime, timezone
from typing import Sequence

ACCURACY_WEIGHT = 0.40
SPEED_WEIGHT = 0.30
CONSISTENCY_WEIGHT = 0.20
RECENCY_WEIGHT = 0.10


def _clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def _parse_iso(ts: str | None) -> datetime | None:
    if not ts:
        return None
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        return None


def compute_weakness(
    progress: dict | None,
    global_avg_ms: float | None = None,
    now: datetime | None = None,
) -> dict:
    """Compute the 4-factor weakness score (0..100, higher = weaker) and mastery status."""
    if not progress or int(progress.get("attempts", 0)) == 0:
        return {
            "status": "new",
            "weakness_score": 50.0,
            "success_rate": 0.0,
            "avg_time_ms": None,
            "days_since_practiced": None,
            "breakdown": {
                "accuracy": 0.0,
                "speed": 0.0,
                "consistency": 0.0,
                "recency": 0.0,
            },
        }

    ref_now = now if now is not None else datetime.now(timezone.utc)
    attempts = int(progress["attempts"])
    successes = int(progress.get("successes", 0))
    confidence = int(progress.get("confidence", 0))
    recent_times = [int(t) for t in (progress.get("recent_times") or []) if t is not None and t > 0]
    avg_time_ms = progress.get("avg_time_ms")
    if avg_time_ms is None and recent_times:
        avg_time_ms = sum(recent_times) / len(recent_times)

    success_rate = successes / attempts
    accuracy_comp = _clamp((1.0 - success_rate) * 100.0)

    if avg_time_ms is not None and global_avg_ms is not None and global_avg_ms > 0:
        ratio = float(avg_time_ms) / float(global_avg_ms)
        speed_comp = _clamp(((ratio - 0.7) / 1.1) * 100.0)
    else:
        speed_comp = 50.0

    if len(recent_times) >= 2 and avg_time_ms is not None and avg_time_ms > 0:
        mean = sum(recent_times) / len(recent_times)
        variance = sum((t - mean) ** 2 for t in recent_times) / len(recent_times)
        cv = math.sqrt(variance) / mean
        consistency_comp = _clamp((cv / 0.6) * 100.0)
    else:
        consistency_comp = 50.0

    last_dt = _parse_iso(progress.get("last_practiced"))
    if last_dt is not None:
        days_since = max(0.0, (ref_now - last_dt).total_seconds() / 86400.0)
        recency_comp = _clamp(days_since * 10.0)
    else:
        days_since = None
        recency_comp = 50.0

    weakness_score = round(
        ACCURACY_WEIGHT * accuracy_comp
        + SPEED_WEIGHT * speed_comp
        + CONSISTENCY_WEIGHT * consistency_comp
        + RECENCY_WEIGHT * recency_comp,
        1,
    )

    if confidence >= 4 or (attempts >= 5 and success_rate >= 0.85 and weakness_score < 30.0):
        status = "mastered"
    elif weakness_score >= 55.0 or success_rate < 0.70:
        status = "weak"
    else:
        status = "learning"

    return {
        "status": status,
        "weakness_score": weakness_score,
        "success_rate": round(success_rate, 4),
        "avg_time_ms": round(float(avg_time_ms), 1) if avg_time_ms is not None else None,
        "days_since_practiced": round(days_since, 1) if days_since is not None else None,
        "breakdown": {
            "accuracy": round(accuracy_comp, 1),
            "speed": round(speed_comp, 1),
            "consistency": round(consistency_comp, 1),
            "recency": round(recency_comp, 1),
        },
    }


def pick_next_case(
    cases: Sequence[dict],
    metrics_by_id: dict[str, dict],
    order: str = "weighted",
    exclude_id: str | None = None,
    seed: int | None = None,
) -> dict | None:
    """Select the next case from ``cases`` using weighted, random, or sequential order."""
    if not cases:
        return None
    if order not in ("weighted", "random", "sequential"):
        raise ValueError(
            f"Invalid selection order {order!r}. Expected 'weighted', 'random', or 'sequential'."
        )

    if order == "sequential":
        if exclude_id is None:
            return cases[0]
        for idx, item in enumerate(cases):
            if item["id"] == exclude_id:
                return cases[(idx + 1) % len(cases)]
        return cases[0]

    pool = [c for c in cases if c["id"] != exclude_id] if (exclude_id and len(cases) > 1) else list(cases)
    rng = random.Random(seed)
    if order == "random":
        return rng.choice(pool)

    weights: list[float] = []
    for item in pool:
        m = metrics_by_id.get(item["id"])
        score = float(m["weakness_score"]) if m else 50.0
        status = m["status"] if m else "new"
        bonus = 25.0 if status == "weak" else (15.0 if status == "new" else 0.0)
        weights.append(max(5.0, score + bonus))
    return rng.choices(pool, weights=weights, k=1)[0]
