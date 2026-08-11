# Submission preflight automation

Before demo or submission, run one repeatable command from the repository root:

```powershell
python scripts/preflight.py
```

It runs all public tests, validates logs and the dashboard contract, then checks
that the required CP1, CP2 and CP3 evidence files exist. It returns a non-zero
exit code when a check fails, making it suitable for a local CI step.

For a quick re-check after only changing evidence files:

```powershell
python scripts/preflight.py --skip-tests
```

The automation does not generate or alter evidence; it only verifies the real
files and technical checks already produced by the team.
