"""Run the repeatable submission checks used by the Day 13 lab.

This is intentionally dependency-free: it wraps the public tests and validators,
then verifies that the required evidence files are present before a demo or push.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_FILES = (
    "CP1_EVIDENCE.md",
    "CP2_DASHBOARD.png",
    "CP2_PROMPT_VERSIONS.jpg",
    "CP2_ROLLBACK.jpg",
    "CP2_TRACES_LIST.png",
    "CP2_TRACES_WATERFALL.png",
    "CP3_METRICS.png",
    "CP3_TRACE_WATERFALL.jpg",
    "CP3_CHALLENGE_INVESTIGATION.md",
)


def run_check(name: str, command: list[str]) -> bool:
    print(f"\n== {name} ==")
    completed = subprocess.run(command, cwd=REPO_ROOT, check=False)
    if completed.returncode == 0:
        print(f"PASS: {name}")
        return True
    print(f"FAIL: {name} (exit {completed.returncode})")
    return False


def check_evidence() -> bool:
    print("\n== Required evidence files ==")
    evidence_dir = REPO_ROOT / "submission" / "evidence"
    missing = [name for name in EVIDENCE_FILES if not (evidence_dir / name).is_file()]
    if missing:
        print("FAIL: missing evidence: " + ", ".join(missing))
        return False
    print(f"PASS: {len(EVIDENCE_FILES)} required evidence files found")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Day 13 submission preflight")
    parser.add_argument(
        "--skip-tests", action="store_true", help="Skip pytest when only checking evidence and validators"
    )
    args = parser.parse_args()

    checks: list[bool] = []
    if not args.skip_tests:
        checks.append(run_check("Public tests", [sys.executable, "-m", "pytest", "-q"]))
    checks.append(run_check("Log validator", [sys.executable, "scripts/validate_logs.py"]))
    checks.append(run_check("Dashboard validator", [sys.executable, "scripts/validate_dashboard.py"]))
    checks.append(check_evidence())

    passed = sum(checks)
    print(f"\nPreflight summary: {passed}/{len(checks)} checks passed")
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
