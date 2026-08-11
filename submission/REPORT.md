# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- Tên nhóm:
- Repository URL:
- Commit SHA cuối:
- Thành viên và vai trò:

## 2. Kết quả kỹ thuật

- Điểm `validate_logs.py`:
- Tổng số traces:
- Số PII leak còn lại:
- Link/đường dẫn dashboard:

## 3. Logging và tracing

- Evidence correlation ID:
- Evidence PII redaction:
- Evidence trace waterfall:
- Giải thích một span đáng chú ý:

### Phần A - Traces trên Langfuse

- Trạng thái kiểm tra local:
  - `GET /health` trả `tracing_enabled: true`
  - `python scripts/load_test.py` đã gửi 10 request thành công
  - `@observe` đã được gắn cho `run`, `retrieve`, `generate`
- Số traces cần chụp trên dashboard: tối thiểu 10
- Evidence cần đính kèm:
  - [Danh sách traces](submission/evidence/CP2_TRACES_LIST.png)
  - [Waterfall trace](submission/evidence/CP2_TRACES_WATERFALL.png)
- Đường dẫn evidence:
  - `submission/evidence/`


## 4. Prompt versioning

- Prompt name:
- Version/label baseline:
- Version/label candidate:
- Trace ID của mỗi version:
- Bằng chứng đổi label hoặc rollback:

## 5. Dashboard, SLO và alerts

- Kết quả `validate_dashboard.py`:
- Evidence dashboard:
- SLO đã chọn và lý do:
- Alert rules và runbook:

## 6. Điều tra challenge

- Challenge ID:
- Triệu chứng từ metrics:
- Trace ID liên quan:
- Log line/correlation ID liên quan:
- Root cause:
- Fix action:
- Preventive measure:

## 7. Đóng góp cá nhân

Với mỗi thành viên, ghi rõ nhiệm vụ và link commit/PR tương ứng.

| Thành viên | Phần việc | Commit/PR | Điều đã học |
|---|---|---|---|
| | | | |
