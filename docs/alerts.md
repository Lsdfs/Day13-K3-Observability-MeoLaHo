# Alert 1: High Latency P95

- Tên: `high_latency_p95`
- Severity: `warning`
- SLI/SLO liên quan: `latency_p95_ms`, mục tiêu `<= 3000 ms` với `99.5%`
- Điều kiện kích hoạt: `latency_p95 > 3000ms for 5 minutes`
- Ảnh hưởng tới người dùng: Người dùng thấy phản hồi chậm, trải nghiệm chat/tra cứu kém mượt và có thể timeout ở các luồng dài hơn.
- Ba bước kiểm tra đầu tiên:
  1. Mở dashboard và xác nhận panel latency có tăng thật, không chỉ là một spike ngắn.
  2. Mở trace chậm nhất trong Langfuse để xem span nào chiếm nhiều thời gian nhất, đặc biệt là retrieval, prompt fetch hoặc generation.
  3. Tìm log cùng `correlation_id` để đối chiếu request nào có `latency_ms` cao và có incident nào đang bật.
- Mitigation tạm thời: Giảm concurrency load test/traffic, tắt incident practice nếu đang bật, hoặc rollback thay đổi gần nhất ở retrieval/prompt nếu trace chỉ ra là nguyên nhân.
- Owner: `on-call-engineer`

## Alert 2: Elevated Error Rate

- Tên: `elevated_error_rate`
- Severity: `critical`
- SLI/SLO liên quan: `error_rate_pct`, mục tiêu `<= 2%` với `99.0%`
- Điều kiện kích hoạt: `error_rate_pct > 5 for 3 minutes`
- Ảnh hưởng tới người dùng: Một phần request thất bại, người dùng nhận lỗi thay vì câu trả lời, đặc biệt khi tải tăng hoặc dependency gặp sự cố.
- Ba bước kiểm tra đầu tiên:
  1. Xác nhận loại lỗi trong `error_breakdown` để biết đang fail ở tầng nào: API, retrieval, prompt, hay dependency.
  2. Mở một trace thất bại trong Langfuse để xem span cuối cùng thành công là gì và lỗi xuất hiện ở đâu.
  3. Lọc log theo `correlation_id` hoặc `error_type` để tìm mẫu lặp lại và xem có incident nào đang bật liên quan tới `tool_fail` hoặc `rag_slow`.
- Mitigation tạm thời: Tắt incident practice, giảm tải, chuyển sang fallback prompt hoặc fallback response nếu dependency ngoài đang không ổn định.
- Owner: `on-call-engineer`

## Alert 3: Cost Budget Exceeded

- Tên: `cost_budget_exceeded`
- Severity: `warning`
- SLI/SLO liên quan: `daily_cost_usd`, mục tiêu `<= 2.5 USD/ngày`
- Điều kiện kích hoạt: `daily_cost_usd > 2.5`
- Ảnh hưởng tới người dùng: Trải nghiệm có thể vẫn còn hoạt động, nhưng chi phí vượt ngân sách làm giảm khả năng duy trì tải, chạy thử nghiệm và mở rộng thí nghiệm khác.
- Ba bước kiểm tra đầu tiên:
  1. Mở dashboard cost để xem tổng chi phí tăng do traffic thật hay do một loại request bất thường.
  2. Kiểm tra trace có prompt/generation bất thường, xem token count hoặc prompt version nào đang đẩy chi phí lên.
  3. Đối chiếu log để xác định feature/session nào tạo ra phần lớn `cost_usd` và có thể đang loop hoặc retry bất thường.
- Mitigation tạm thời: Giảm concurrency, dừng incident practice không cần thiết, rút ngắn prompt hoặc giới hạn request trong demo/lab để giữ ngân sách.
- Owner: `team-lead`
