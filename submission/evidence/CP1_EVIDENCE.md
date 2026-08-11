# CP1 Evidence - Structured Logging, Correlation ID & PII

## Log Validator

Command:

```powershell
python scripts\validate_logs.py
```

Result:

```text
Total log records analyzed: 20
Records with missing required fields: 0
Records with missing enrichment (context): 0
Unique correlation IDs found: 10
Potential PII leaks detected: 0
Estimated Score: 100/100
```

## Test Suite

Command:

```powershell
python -m pytest -q
```

Result:

```text
23 passed, 2 warnings in 2.80s
```

## Log Excerpt

```json
{"service": "api", "payload": {"message_preview": "What is your refund policy? My email is [REDACTED_EMAIL]"}, "event": "request_received", "feature": "qa", "env": "dev", "model": "claude-sonnet-4-5", "user_id_hash": "2055254ee30a", "correlation_id": "req-ba7e5bed", "session_id": "s01", "level": "info", "ts": "2026-08-11T03:24:17.663662Z"}
{"service": "api", "payload": {"message_preview": "Here is my phone [REDACTED_PHONE_VN], what should be logged?"}, "event": "request_received", "feature": "qa", "env": "dev", "model": "claude-sonnet-4-5", "user_id_hash": "64f6ec689229", "correlation_id": "req-23bfc345", "session_id": "s05", "level": "info", "ts": "2026-08-11T03:24:22.630134Z"}
```

