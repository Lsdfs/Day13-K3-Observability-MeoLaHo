from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean
from typing import Any


LOG_PATH = Path("data/logs.jsonl")
DEFAULT_TIME_RANGE_MINUTES = 60


@dataclass(frozen=True)
class DashboardSnapshot:
    latency_ms: list[float]
    traffic: int
    error_rate_pct: float
    error_breakdown: dict[str, int]
    total_cost_usd: float
    avg_cost_usd: float
    tokens_in_total: int
    tokens_out_total: int
    quality_avg: float
    by_minute: list[dict[str, Any]]


def load_logs(path: Path = LOG_PATH) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return records


def _minute_bucket(ts: str) -> str:
    return ts[:16] if len(ts) >= 16 else ts


def build_snapshot(records: list[dict[str, Any]]) -> DashboardSnapshot:
    response_events = [rec for rec in records if rec.get("event") == "response_sent"]
    request_received = [rec for rec in records if rec.get("event") == "request_received"]
    request_failed = [rec for rec in records if rec.get("event") == "request_failed"]

    latencies = [float(rec["latency_ms"]) for rec in response_events if rec.get("latency_ms") is not None]
    costs = [float(rec["cost_usd"]) for rec in response_events if rec.get("cost_usd") is not None]
    tokens_in_total = sum(int(rec.get("tokens_in", 0)) for rec in response_events)
    tokens_out_total = sum(int(rec.get("tokens_out", 0)) for rec in response_events)
    quality_scores = [float(rec["quality_score"]) for rec in response_events if rec.get("quality_score") is not None]

    total_errors = len(request_failed)
    total_requests = len(request_received) + total_errors
    error_rate_pct = round((total_errors / total_requests * 100) if total_requests else 0.0, 2)
    error_breakdown = dict(Counter(rec.get("error_type", "unknown") for rec in request_failed))

    minute_costs: dict[str, float] = defaultdict(float)
    minute_counts: dict[str, int] = defaultdict(int)
    for rec in response_events:
        ts = rec.get("ts")
        if not isinstance(ts, str):
            continue
        bucket = _minute_bucket(ts)
        minute_costs[bucket] += float(rec.get("cost_usd", 0.0))
        minute_counts[bucket] += 1

    by_minute = [
        {"minute": minute, "cost_usd": round(minute_costs[minute], 6), "responses": minute_counts[minute]}
        for minute in sorted(minute_costs)
    ]

    return DashboardSnapshot(
        latency_ms=latencies,
        traffic=len(request_received),
        error_rate_pct=error_rate_pct,
        error_breakdown=error_breakdown,
        total_cost_usd=round(sum(costs), 6),
        avg_cost_usd=round(mean(costs), 6) if costs else 0.0,
        tokens_in_total=tokens_in_total,
        tokens_out_total=tokens_out_total,
        quality_avg=round(mean(quality_scores), 4) if quality_scores else 0.0,
        by_minute=by_minute,
    )


def percentile(values: list[float], p: int) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    rank = (p / 100) * (len(ordered) - 1)
    lower = int(rank)
    upper = min(lower + 1, len(ordered) - 1)
    weight = rank - lower
    return round(ordered[lower] * (1 - weight) + ordered[upper] * weight, 2)
