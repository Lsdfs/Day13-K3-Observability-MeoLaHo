from __future__ import annotations

from pathlib import Path

import streamlit as st

from app.dashboard_data import LOG_PATH, build_snapshot, load_logs, percentile
from app.cli import configure_utf8_stdio


configure_utf8_stdio()

st.set_page_config(page_title="Day 13 AI Observability", layout="wide")

st.title("Day 13 AI Observability")
st.caption("Source chuẩn: data/logs.jsonl. Langfuse dùng để mở trace/prompt version khi điều tra sâu.")

records = load_logs(LOG_PATH)
snapshot = build_snapshot(records)

st.subheader("Time Range")
st.write("Default: 60 minutes | Refresh: 30 seconds")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Latency P50", f"{percentile(snapshot.latency_ms, 50):.0f} ms")
with col2:
    st.metric("Latency P95", f"{percentile(snapshot.latency_ms, 95):.0f} ms")
with col3:
    st.metric("Latency P99", f"{percentile(snapshot.latency_ms, 99):.0f} ms")

st.divider()
col4, col5 = st.columns(2)
with col4:
    st.metric("Traffic", snapshot.traffic)
    st.line_chart([item["responses"] for item in snapshot.by_minute], height=200)
    st.caption("Request traffic by minute")
with col5:
    st.metric("Error rate", f"{snapshot.error_rate_pct:.2f}%")
    st.bar_chart(snapshot.error_breakdown or {"no_errors": 0}, height=200)
    st.caption("Error breakdown")

st.divider()
col6, col7 = st.columns(2)
with col6:
    st.metric("Total cost", f"${snapshot.total_cost_usd:.4f}")
    st.line_chart([item["cost_usd"] for item in snapshot.by_minute], height=200)
    st.caption("Cost over time")
with col7:
    st.metric("Average cost", f"${snapshot.avg_cost_usd:.4f}")
    st.metric("Tokens in", snapshot.tokens_in_total)
    st.metric("Tokens out", snapshot.tokens_out_total)

st.divider()
st.metric("Quality proxy", f"{snapshot.quality_avg:.2f}")
st.line_chart([snapshot.quality_avg], height=120)

st.divider()
st.subheader("Panel Contract")
st.dataframe(
    [
        {
            "panel": "latency",
            "source": "data/logs.jsonl",
            "metric": "latency_ms",
            "agg": "p50/p95/p99",
            "threshold": "p95 <= 3000 ms",
        },
        {
            "panel": "traffic",
            "source": "data/logs.jsonl",
            "metric": "request_received",
            "agg": "count / rate_per_minute",
            "threshold": ">= 1 request/min",
        },
        {
            "panel": "errors",
            "source": "data/logs.jsonl",
            "metric": "request_failed/error_type",
            "agg": "error_rate_pct / count_by_value",
            "threshold": "error_rate_pct <= 2%",
        },
        {
            "panel": "cost",
            "source": "data/logs.jsonl",
            "metric": "cost_usd",
            "agg": "sum_by_minute / total",
            "threshold": "total <= 2.5 USD",
        },
        {
            "panel": "tokens",
            "source": "data/logs.jsonl",
            "metric": "tokens_in/tokens_out",
            "agg": "sum_by_field",
            "threshold": "<= 50000",
        },
        {
            "panel": "quality",
            "source": "data/logs.jsonl",
            "metric": "quality_score",
            "agg": "mean",
            "threshold": "mean >= 0.75",
        },
    ],
    hide_index=True,
)
