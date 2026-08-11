# Alert and Runbook

Each alert is based on a user-facing symptom or an SLO, not an internal implementation name.

## Alert 1: High Latency P95

- Name: `high-api-latency-p95`
- Severity: `warning`
- Related SLI/SLO: `latency_p95_ms <= 3000 ms` (target 99.5%).
- Trigger: P95 latency is greater than 3000 ms for 5 consecutive minutes.
- User impact: chat responses are slow and can time out.
- First checks:
  1. Confirm the rise in **Latency percentiles** (P95 and P99) over the 60-minute dashboard window.
  2. Filter slow `response_sent` events in `data/logs.jsonl` and record the `correlation_id`.
  3. Open the trace for that correlation ID to determine whether retrieval, prompt fetch, or generation is slow.
- Temporary mitigation: reduce concurrency; disable a practice incident; use the retrieval fallback if the retrieval span is the bottleneck.
- Owner: `dashboard-slo`.

## Alert 2: Elevated Error Rate

- Name: `elevated-api-error-rate`
- Severity: `critical`
- Related SLI/SLO: `error_rate_pct <= 2%` (target 99.0%).
- Trigger: error rate is greater than 2% for 5 consecutive minutes.
- User impact: some chat requests fail instead of returning an answer.
- First checks:
  1. Compare `request_failed` to `request_received` on **Error rate and breakdown**.
  2. Group failures by `error_type` to identify the dominant error.
  3. Inspect logs and the corresponding trace by correlation ID.
- Temporary mitigation: disable the failing practice incident, retry safe requests, and use a fallback if a dependency is failing.
- Owner: `dashboard-slo`.

## Alert 3: Cost Budget Exceeded

- Name: `cost-budget-exceeded`
- Severity: `warning`
- Related SLI/SLO: `daily_cost_usd <= 2.5 USD` (target 100.0%).
- Trigger: total cost is greater than 2.5 USD in the dashboard day/window.
- User impact: the app may remain available, but unexpected cost reduces the capacity to run and scale the service.
- First checks:
  1. Inspect **Cost over time** and **Input and output tokens** to distinguish increased traffic from expensive requests.
  2. Compare traces for requests with high token usage and check prompt version metadata.
  3. Use log `feature` and `session_id` fields to identify the requests contributing the most `cost_usd`.
- Temporary mitigation: reduce concurrency, stop unneeded practice incidents, and roll back a prompt version that expands token usage.
- Owner: `dashboard-slo`.
