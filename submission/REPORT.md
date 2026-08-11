# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- Tên nhóm:
- Repository URL:
- Commit SHA cuối:
- Thành viên và vai trò:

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

- Challenge ID:
- Triệu chứng từ metrics:
- Trace ID liên quan:
- Log line/correlation ID liên quan:
- Root cause:
- Fix action:
- Preventive measure:

## 7. Đóng góp cá nhân

| Thành viên | Phần việc | Commit/PR | Điều đã học |
|---|---|---|---|
| | | | |
