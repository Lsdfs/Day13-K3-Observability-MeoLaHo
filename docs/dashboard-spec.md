# Yêu cầu dashboard

Contract có thể kiểm tra bằng máy nằm tại `config/dashboard.yaml`. Hướng dẫn dựng và kiểm tra runtime nằm tại [DASHBOARD_SETUP.md](DASHBOARD_SETUP.md).

Dashboard chính cần đủ 6 nhóm thông tin và bám đúng contract hiện tại:

1. Latency: `latency_p50`, `latency_p95`, `latency_p99`.
2. Traffic: `traffic`.
3. Error: `error_rate_pct`, `error_breakdown`.
4. Cost: `total_cost_usd`, `avg_cost_usd`.
5. Tokens: `tokens_in_total`, `tokens_out_total`.
6. Quality: `quality_avg`.

## Spec đề xuất

| Panel | Nguồn dữ liệu | Đơn vị | Khoảng thời gian mặc định | Threshold / SLO line | Ghi chú |
|---|---|---|---|---|---|
| Latency percentiles | `/metrics` → `latency_p50`, `latency_p95`, `latency_p99` | `ms` | `1h` | `p95 <= 3000` | Biểu đồ line hoặc 3 single values |
| Request traffic | `/metrics` → `traffic` | `requests_per_minute` | `1h` | `rate_per_minute >= 1` | Counter hoặc gauge |
| Error rate and breakdown | `/metrics` → `error_rate_pct`, `error_breakdown` | `percent` | `1h` | `error_rate_pct <= 2` | Line + bảng breakdown theo loại lỗi |
| Cost over time | `/metrics` → `total_cost_usd`, `avg_cost_usd` | `usd` | `1h` | `total <= 2.5` | Total cost hiện tại so với budget |
| Input and output tokens | `/metrics` → `tokens_in_total`, `tokens_out_total` | `tokens` | `1h` | `sum_by_field <= 50000` | Tổng token in/out |
| Quality proxy | `/metrics` → `quality_avg` | `score_0_to_1` | `1h` | `mean >= 0.75` | Chỉ số chất lượng trung bình |

## Công cụ hiển thị

- Nếu dùng Langfuse hoặc Grafana, chụp screenshot dashboard runtime.
- Nếu không có dashboard runtime, file `config/dashboard.yaml` là spec chuẩn để nộp và validator sẽ kiểm tra contract.
- Panel chính nên giữ trong khoảng 6–8 panel, không cần thêm widget phụ.
- Screenshot phải thấy tên panel và time range mặc định.

## Dữ liệu hiện tại từ `/metrics`

Snapshot gần nhất:

```json
{"traffic":10,"latency_p50":1094.0,"latency_p95":2453.0,"latency_p99":2453.0,"avg_cost_usd":0.002,"total_cost_usd":0.0202,"tokens_in_total":330,"tokens_out_total":1278,"error_rate_pct":0.0,"error_breakdown":{},"quality_avg":0.88}
```

## Kiểm tra contract

```bash
python scripts/validate_dashboard.py
```

Kết quả mong đợi:

```text
HỢP LỆ: 6/6 panel có trong dashboard contract.
```
