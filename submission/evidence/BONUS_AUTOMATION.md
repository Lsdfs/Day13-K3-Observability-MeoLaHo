# Bonus evidence — submission preflight automation

The repository includes `scripts/preflight.py`, a repeatable pre-demo and
pre-submission automation. It runs public tests, `validate_logs.py`,
`validate_dashboard.py`, and verifies that the CP1/CP2/CP3 evidence files are
present. Any failed step returns a non-zero exit code.

Run:

```powershell
python scripts/preflight.py
```

Implementation details and the quick evidence-only mode are documented in
`docs/PREFLIGHT_AUTOMATION.md`.
