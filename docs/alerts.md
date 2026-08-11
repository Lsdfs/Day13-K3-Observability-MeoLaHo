# Template Alert và Runbook

Mỗi alert phải dựa trên triệu chứng người dùng hoặc SLO, không dựa trực tiếp vào tên implementation nội bộ.

## Alert 1

- Tên: High API latency P95
- Severity: warning
- SLI/SLO liên quan: `latency_p95_ms <= 3000 ms` (target 99.5%).
- Điều kiện và thời gian duy trì: P95 latency lớn hơn 3000 ms trong 5 phút liên tục.
- Ảnh hưởng tới người dùng: phản hồi chat chậm, nguy cơ timeout.
- Ba bước kiểm tra đầu tiên:
  1. Xem panel **Latency percentiles** trong 60 phút và xác nhận P95/P99 cùng tăng.
  2. Lọc các `response_sent` chậm trong `data/logs.jsonl`, lấy `correlation_id`.
  3. Mở trace cùng correlation ID để xác định span API, retrieval hay LLM chậm.
- Mitigation tạm thời: giảm concurrency, tắt incident đang bật; nếu retrieval chậm thì dùng fallback/giảm phạm vi truy xuất.
- Owner: dashboard-slo.

## Alert 2

- Tên: Elevated API error rate
- Severity: critical
- SLI/SLO liên quan: `error_rate_pct <= 2%` (target 99.0%).
- Điều kiện và thời gian duy trì: error rate lớn hơn 2% trong 5 phút liên tục.
- Ảnh hưởng tới người dùng: một phần request chat thất bại thay vì nhận câu trả lời.
- Ba bước kiểm tra đầu tiên:
  1. So sánh số `request_failed` với `request_received` trên panel **Error rate and breakdown**.
  2. Nhóm theo `error_type` để nhận biết lỗi chiếm ưu thế.
  3. Tra log theo correlation ID bị lỗi, rồi mở trace tương ứng nếu tracing đang bật.
- Mitigation tạm thời: tắt incident gây lỗi, retry các request an toàn và chuyển sang fallback nếu dependency lỗi.
- Owner: dashboard-slo.

## Alert 3

- Tên: Low response quality
- Severity: warning
- SLI/SLO liên quan: `quality_score_avg >= 0.75` (target 95.0%).
- Điều kiện và thời gian duy trì: quality proxy trung bình nhỏ hơn 0.75 trong 15 phút liên tục.
- Ảnh hưởng tới người dùng: câu trả lời có thể kém hữu ích dù request vẫn thành công.
- Ba bước kiểm tra đầu tiên:
  1. Xem panel **Quality proxy** cùng panel latency/error để phân biệt giảm chất lượng với lỗi hạ tầng.
  2. Lấy vài correlation ID có quality thấp từ `response_sent`.
  3. So sánh trace prompt/version và retrieval span của các request này với baseline.
- Mitigation tạm thời: rollback prompt label về phiên bản đã xác nhận, hoặc tạm dùng local fallback theo hướng dẫn tracing.
- Owner: dashboard-slo.
