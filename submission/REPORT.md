# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- Tên nhóm: 2004
- Repository URL: `https://github.com/Lsdfs/K3-DAY13-2A202601739.git`
- Commit SHA cuối: `d439ef8` (baseline before final roster update)
- Thành viên và vai trò:
  - Chu Thị Yến Khanh (2A202601739) — Trưởng nhóm; Dashboard, SLO và alerts.
  - Nguyễn Trọng Dũng (2A202601965) — Challenge investigation, evidence và report.
  - Vũ Quang Tùng (2A202601545) — Langfuse tracing và prompt versioning.
  - Trần Tuấn Trung (2A202601769) — JSON logging, correlation ID và PII redaction.

## 2. Kết quả kỹ thuật

- Điểm `validate_logs.py`: 100/100.
- Tổng số traces: 12 trace Checkpoint 2 đã xác minh qua Langfuse API.
- Số PII leak còn lại: 0 trong lần kiểm tra runtime.
- Link/đường dẫn dashboard: `dashboard_streamlit.py` / `http://localhost:8501`.

## 3. Logging và tracing

- Evidence correlation ID: `submission/evidence/CP1_EVIDENCE.md`.
- Evidence PII redaction: `submission/evidence/CP1_EVIDENCE.md`.
- Evidence trace waterfall: `submission/evidence/CP2_TRACES_WATERFALL.png`.
- Giải thích một span đáng chú ý: xem `submission/evidence/CP2_TRACES_EVIDENCE.md`.

## 4. Prompt versioning

- Prompt name: `day13-chat`.
- Version/label baseline: V1 — `baseline`, `production` (final production state).
- Version/label candidate: V2 — `candidate`.
- Trace ID của mỗi version: V1 baseline `108bbe2fab5609887a9532d4ab31ee55`; V2 candidate `1e3cb0309248a8561cf0e917f950dfd4`.
- Bằng chứng đổi label hoặc rollback: `production` moved to V2 (`aad817d790873ce2c616cb39a34b4dd2`) and rolled back to V1 (`02f8760d8ac72386e02aca5330e00284`). See `submission/evidence/CP2_TRACES_EVIDENCE.md`.

## 5. Dashboard, SLO và alerts

- Kết quả `validate_dashboard.py`: HỢP LỆ — 6/6 panel.
- Evidence dashboard: `submission/evidence/CP2_DASHBOARD.png`.
- SLO đã chọn và lý do: P95 latency ≤ 3000 ms, error rate ≤ 2%, cost ≤ 2.5 USD, quality ≥ 0.75; thresholds are defined in `config/slo.yaml`.
- Alert rules và runbook: `config/alert_rules.yaml` and `docs/alerts.md`.

## 6. Điều tra challenge

- Challenge ID: `day13-k3-observability-v1` (Cohort K3, seed 1303) — từ `config/challenge.json` do Lab Coach release.
- Triệu chứng từ metrics: `latency_p95` tăng 893 ms → 3398 ms (vượt `latency_threshold_ms=2000`); `error_rate_pct`, `avg_cost_usd`, `quality_avg` đều bình thường → triệu chứng chỉ là latency.
- Trace ID liên quan: `a99ae91f70b13ce3b7032010a3eccdf0` (session `k3-challenge-s02`); waterfall: span `retrieve` = 2.503 s vs `generate` = 0.155 s.
- Log line/correlation ID liên quan: `req-96accb5a` — log `response_sent` ghi `latency_ms: 2659`, `feature: refund` (đối chứng cùng feature khi incident OFF chỉ 155 ms).
- Root cause: incident `rag_slow` — `app/mock_rag.py::retrieve()` thêm `time.sleep(2.5)` khi `STATE["rag_slow"]` bật (mô phỏng RAG/vector store chậm).
- Fix action: khôi phục vector store về trạng thái khỏe mạnh; thêm timeout + fallback cho `retrieve()`; kiểm tra độ trễ/tài nguyên vector DB.
- Preventive measure: đặt SLO latency riêng cho span `retrieve` và alert khi p95 vượt ngưỡng; thêm circuit breaker + cache cho RAG để giảm blast radius.

Chi tiết đầy đủ 3 lớp Metrics → Traces → Logs: `submission/evidence/CP3_CHALLENGE_INVESTIGATION.md`.

## 7. Đóng góp cá nhân

| Thành viên | Phần việc | Commit/PR | Điều đã học |
|---|---|---|---|
| Chu Thị Yến Khanh (2A202601739) | Trưởng nhóm; dashboard 6 panel, SLO, alert và runbook | `3931775`, `7b8c5aa`, `084d42d` | Dùng log làm nguồn chuẩn cho dashboard; đặt threshold/SLO có thể điều tra được. |
| Nguyễn Trọng Dũng (2A202601965) | Challenge `rag_slow`, evidence Metrics → Traces → Logs, report | PR #3 / `b6bfd00` | Khoanh vùng bottleneck bằng waterfall và correlation ID. |
| Vũ Quang Tùng (2A202601545) | Langfuse traces, prompt V1/V2, Streamlit dashboard foundation | PR #2 / `6cce04e` | Prompt labels và version metadata giúp rollout/rollback an toàn. |
| Trần Tuấn Trung (2A202601769) | Correlation ID, log enrichment, PII redaction | PR #1 / `9713afa` | Context logging và redaction phải thực hiện trước khi log được lưu. |
