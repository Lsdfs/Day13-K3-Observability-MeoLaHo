from app import metrics
from app.metrics import percentile


def test_percentile_basic() -> None:
    assert percentile([100, 200, 300, 400], 50) >= 100


def test_snapshot_reports_error_rate(monkeypatch) -> None:
    monkeypatch.setattr(metrics, "TRAFFIC", 3)
    metrics.ERRORS.clear()
    metrics.ERRORS.update({"RuntimeError": 1})

    data = metrics.snapshot()

    assert data["error_rate_pct"] == 25.0
    assert data["error_breakdown"] == {"RuntimeError": 1}

    metrics.ERRORS.clear()
