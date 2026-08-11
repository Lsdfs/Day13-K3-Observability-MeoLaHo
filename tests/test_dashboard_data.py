from __future__ import annotations

import json
from pathlib import Path

from app.dashboard_data import build_snapshot, load_logs, percentile


def test_dashboard_snapshot_uses_response_and_error_logs(tmp_path: Path) -> None:
    log_path = tmp_path / "logs.jsonl"
    log_path.write_text(
        "\n".join(
            [
                json.dumps(
                    {
                        "event": "request_received",
                        "ts": "2026-08-11T04:31:07.358581Z",
                    }
                ),
                json.dumps(
                    {
                        "event": "response_sent",
                        "ts": "2026-08-11T04:31:07.521892Z",
                        "latency_ms": 151,
                        "cost_usd": 0.002562,
                        "tokens_in": 39,
                        "tokens_out": 163,
                        "quality_score": 0.9,
                    }
                ),
                json.dumps(
                    {
                        "event": "request_failed",
                        "ts": "2026-08-11T04:31:08.000000Z",
                        "error_type": "RuntimeError",
                    }
                ),
            ]
        ),
        encoding="utf-8",
    )

    records = load_logs(log_path)
    snapshot = build_snapshot(records)

    assert snapshot.traffic == 1
    assert snapshot.error_rate_pct == 50.0
    assert snapshot.error_breakdown == {"RuntimeError": 1}
    assert snapshot.total_cost_usd == 0.002562
    assert snapshot.tokens_in_total == 39
    assert snapshot.tokens_out_total == 163
    assert snapshot.quality_avg == 0.9
    assert percentile(snapshot.latency_ms, 95) == 151.0


def test_percentile_handles_empty_input() -> None:
    assert percentile([], 95) == 0.0
