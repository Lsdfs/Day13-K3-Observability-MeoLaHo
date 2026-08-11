# CP3 — Challenge Investigation Evidence

**Challenge ID:** `day13-k3-observability-v1` (Cohort K3, seed 1303)
**Nguồn đề bài:** `config/challenge.json` (do Lab Coach release)
**Quy trình điều tra:** Metrics → Traces → Logs

---

## Bước 1 — Metrics: Phát hiện triệu chứng

Lệnh: `curl http://localhost:8000/metrics | python -m json.tool`

| Chỉ số | Baseline (incident OFF) | Sau challenge (incident ON) | Nhận xét |
|---|---|---|---|
| `latency_p95` | 893 ms | **3398 ms** | Tăng ~4x — vượt `latency_threshold_ms=2000` của challenge |
| `latency_p50` | 156 ms | 156 ms | Không đổi — chỉ tail latency bị ảnh hưởng |
| `error_rate_pct` | 0.0 | 0.0 | Bình thường |
| `avg_cost_usd` | 0.0021 | 0.0021 | Bình thường |
| `quality_avg` | 0.88 | 0.87 | Bình thường |

**Ảnh chụp:** `CP3_METRICS.png` — output `/metrics` (hoặc dashboard) ghi nhận `latency_p95` tăng vọt.

**Kết luận triệu chứng:** Chỉ **latency** tăng vọt; error, cost, quality đều bình thường.
Điều này loại trừ `tool_fail` (error rate tăng) và `cost_spike` (cost tăng), khoanh vùng về nhóm sự cố **latency**.

Wall-clock từ `load_test.py --challenge --concurrency 5` (tất cả feature `refund`):

```
Challenge: day13-k3-observability-v1 | Cohort: K3
[200] req-65b1d893 | refund | 10712.6ms
[200] req-03d03137 | refund | 10714.0ms
[200] req-96accb5a | refund | 13379.7ms
[200] req-9761054c | refund | 13379.7ms
[200] req-c8ffd313 | refund | 13380.7ms
```

---

## Bước 2 — Traces: Khoanh vùng vị trí

Trace của một request refund chậm (Langfuse):

- **Trace ID:** `a99ae91f70b13ce3b7032010a3eccdf0`
- **Session ID:** `k3-challenge-s02`
- **Correlation ID (metadata):** `req-96accb5a`
- **Trace latency:** 2.66 s

Waterfall (span con lồng dưới `run`):

| Span | Type | Duration |
|---|---|---|
| `run` | generation (parent) | 2.660 s |
| **`retrieve`** | span | **2.503 s** ← thủ phạm |
| `generate` | span | 0.155 s (bình thường) |

**Ảnh chụp:** `CP3_TRACE_WATERFALL.jpg` — waterfall trên Langfuse của trace `a99ae91f70b13ce3b7032010a3eccdf0`, thấy rõ span `retrieve` chiếm gần trọn thời gian.

**Kết luận vị trí:** ~2.5 s của toàn bộ request nằm ở span `retrieve` (RAG retrieval), không phải LLM `generate`.

---

## Bước 3 — Logs: Chứng minh root cause

Lọc log theo correlation ID của request chậm:

```bash
python -c "
import json
for line in open('data/logs.jsonl'):
    rec = json.loads(line)
    if rec.get('correlation_id') == 'req-96accb5a':
        print(json.dumps(rec, indent=2, ensure_ascii=False))
"
```

Kết quả (rút gọn):

```json
{ "event": "request_received", "feature": "refund", "correlation_id": "req-96accb5a",
  "session_id": "k3-challenge-s02", "payload": {"message_preview": "What proof is required for a refund?"} }
{ "event": "response_sent", "feature": "refund", "correlation_id": "req-96accb5a",
  "latency_ms": 2659, "quality_score": 0.9, "cost_usd": 0.001428 }
```

**Đối chứng sạch (cùng feature `refund`, incident OFF):**

```
POST /chat feature=refund -> latency_ms: 155 | cid: req-3377e2c5
```

→ Cùng một feature: incident OFF = **155 ms**, incident ON = **2659 ms**. Chênh lệch ~2.5 s.

**Root cause (từ code):** `app/mock_rag.py` — hàm `retrieve()` gọi `time.sleep(2.5)` khi
`STATE["rag_slow"]` bật (mô phỏng RAG/vector store bị chậm). Đây chính là incident `rag_slow`
được khai báo trong `config/challenge.json`.

---

## Tổng hợp 3 lớp

- **Triệu chứng:** `latency_p95` 893 ms → 3398 ms (chỉ latency; error/cost/quality bình thường).
- **Vị trí:** span `retrieve` = 2.503 s trong trace `a99ae91f70b13ce3b7032010a3eccdf0`.
- **Nguyên nhân gốc:** RAG retrieval chậm — `retrieve()` thêm 2.5 s delay (incident `rag_slow`).
- **Fix action (nếu production):** rollback/khôi phục vector store về trạng thái khỏe mạnh; thêm
  timeout ngắn + fallback cho `retrieve()`; kiểm tra tài nguyên/độ trễ của vector DB.
- **Preventive measure:** đặt SLO latency cho span `retrieve` riêng; alert khi p95 span retrieve
  vượt ngưỡng; thêm circuit breaker + cache cho RAG để giảm blast radius.
