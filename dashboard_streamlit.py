from __future__ import annotations

import streamlit as st

from app.cli import configure_utf8_stdio
from app.dashboard_data import LOG_PATH, build_snapshot, load_logs, percentile


LATENCY_SLO_MS = 3000
ERROR_SLO_PCT = 2.0
COST_SLO_USD = 2.5
TOKEN_SLO = 50000
QUALITY_SLO = 0.75


configure_utf8_stdio()
st.set_page_config(page_title="Day 13 AI Observability", page_icon="📈", layout="wide")


def status(value: float, threshold: float, *, lower_is_better: bool = True) -> str:
    passing = value <= threshold if lower_is_better else value >= threshold
    return "✅ Within SLO" if passing else "⚠️ SLO breached"


records = load_logs(LOG_PATH)
snapshot = build_snapshot(records)
latency_p50 = percentile(snapshot.latency_ms, 50)
latency_p95 = percentile(snapshot.latency_ms, 95)
latency_p99 = percentile(snapshot.latency_ms, 99)
trend = snapshot.by_minute

st.title("Day 13 AI Observability")
st.caption("Source: `data/logs.jsonl` · Time range: last 60 minutes · Refresh target: 30 seconds")

if not records:
    st.warning("No request logs yet. Start the API, then run `python scripts/load_test.py --concurrency 5`.")
elif len(trend) < 2:
    st.info("Only one time bucket is available. Run another load test a minute later to make time-series charts meaningful.")

left, right = st.columns(2)
with left:
    with st.container(border=True):
        st.subheader("1. Latency percentiles")
        first, second, third = st.columns(3)
        first.metric("P50", f"{latency_p50:.0f} ms")
        second.metric("P95", f"{latency_p95:.0f} ms")
        third.metric("P99", f"{latency_p99:.0f} ms")
        st.caption(f"SLO: P95 ≤ {LATENCY_SLO_MS} ms · {status(latency_p95, LATENCY_SLO_MS)}")
        if snapshot.latency_ms:
            st.bar_chart({"latency_ms": snapshot.latency_ms}, height=160)
        else:
            st.caption("No `response_sent.latency_ms` records yet.")

with right:
    with st.container(border=True):
        st.subheader("2. Request traffic")
        st.metric("Requests received", snapshot.traffic)
        st.caption("SLO: at least 1 request/minute during an active demo.")
        if trend:
            st.bar_chart(trend, x="minute", y="responses", height=160)
        else:
            st.caption("No `request_received` records yet.")

left, right = st.columns(2)
with left:
    with st.container(border=True):
        st.subheader("3. Error rate and breakdown")
        st.metric("Error rate", f"{snapshot.error_rate_pct:.2f}%")
        st.caption(f"SLO: ≤ {ERROR_SLO_PCT:.0f}% · {status(snapshot.error_rate_pct, ERROR_SLO_PCT)}")
        if snapshot.error_breakdown:
            st.bar_chart(snapshot.error_breakdown, height=160)
        else:
            st.success("No failed requests in the selected log window.")

with right:
    with st.container(border=True):
        st.subheader("4. Cost over time")
        st.metric("Total cost", f"${snapshot.total_cost_usd:.4f}")
        st.caption(f"SLO: ≤ ${COST_SLO_USD:.2f} · {status(snapshot.total_cost_usd, COST_SLO_USD)}")
        if trend:
            st.bar_chart(trend, x="minute", y="cost_usd", height=160)
        else:
            st.caption("No `response_sent.cost_usd` records yet.")

left, right = st.columns(2)
with left:
    with st.container(border=True):
        st.subheader("5. Input and output tokens")
        first, second = st.columns(2)
        first.metric("Input tokens", snapshot.tokens_in_total)
        second.metric("Output tokens", snapshot.tokens_out_total)
        total_tokens = snapshot.tokens_in_total + snapshot.tokens_out_total
        st.caption(f"SLO: ≤ {TOKEN_SLO:,} total tokens · {status(total_tokens, TOKEN_SLO)}")
        if total_tokens:
            st.bar_chart({"tokens": {"input": snapshot.tokens_in_total, "output": snapshot.tokens_out_total}}, height=160)
        else:
            st.caption("No token data yet.")

with right:
    with st.container(border=True):
        st.subheader("6. Quality proxy")
        st.metric("Average quality", f"{snapshot.quality_avg:.2f}")
        st.caption(f"SLO: ≥ {QUALITY_SLO:.2f} · {status(snapshot.quality_avg, QUALITY_SLO, lower_is_better=False)}")
        st.progress(min(max(snapshot.quality_avg, 0.0), 1.0), text=f"Quality score: {snapshot.quality_avg:.0%}")

with st.expander("Data used by this dashboard"):
    st.write(f"Loaded {len(records)} JSON log records from `{LOG_PATH}`.")
    st.dataframe(trend or [{"minute": "No response data", "responses": 0, "cost_usd": 0.0}], hide_index=True)
