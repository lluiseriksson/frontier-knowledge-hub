#!/usr/bin/env python3
"""
Deterministic integrity verifier for lluiseriksson/frontier-knowledge-hub.
Checks JSON schemas, runs all pure-stdlib certificate verifiers, and optionally
compiles all zero-dependency Lean 4.36.0 proofs with -DwarningAsError=true.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LEAN = Path(r"C:\Users\lluis\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe")


def check_json_files() -> list[tuple[str, bool, str]]:
    targets = [
        HUB_ROOT / "index" / "lluis_repos_map.json",
        HUB_ROOT / "ledger" / "verified_lemmas.json",
        HUB_ROOT / "dispatch" / "agent_opportunities.json",
    ]
    results = []
    for path in targets:
        if not path.exists():
            results.append((str(path.relative_to(HUB_ROOT)), False, "missing"))
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
            results.append((str(path.relative_to(HUB_ROOT)), True, "valid JSON"))
        except Exception as exc:
            results.append((str(path.relative_to(HUB_ROOT)), False, str(exc)))
    return results


def check_python_verifiers() -> list[tuple[str, bool, str]]:
    results = []
    for script in sorted((HUB_ROOT / "contributions").glob("*/src/verify_*.py")):
        proc = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(HUB_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            check=False,
        )
        ok = proc.returncode == 0
        tail = (proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr.strip())[:160]
        results.append((str(script.relative_to(HUB_ROOT)), ok, tail))
    return results


def check_lean_files(lean_bin: Path) -> list[tuple[str, bool, str]]:
    results = []
    if not lean_bin.exists():
        return [("lean4", False, f"binary not found at {lean_bin}")]
    for lean_file in sorted((HUB_ROOT / "contributions").glob("*/lean/*.lean")):
        proc = subprocess.run(
            [str(lean_bin), "-DwarningAsError=true", str(lean_file)],
            cwd=str(HUB_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=240,
            check=False,
        )
        ok = proc.returncode == 0
        msg = "EXIT 0 (0 warnings, 0 errors)" if ok else (proc.stderr or proc.stdout).strip()[:240]
        results.append((str(lean_file.relative_to(HUB_ROOT)), ok, msg))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify frontier-knowledge-hub artifacts.")
    parser.add_argument("--with-lean", action="store_true", help="Also recompile all Lean 4 proofs with -DwarningAsError=true")
    parser.add_argument("--lean-bin", default=str(DEFAULT_LEAN), help="Path to lean.exe")
    args = parser.parse_args()

    report = {
        "json": check_json_files(),
        "python_verifiers": check_python_verifiers(),
    }
    if args.with_lean:
        report["lean"] = check_lean_files(Path(args.lean_bin))

    all_ok = all(ok for group in report.values() for _, ok, _ in group)
    print(json.dumps({"all_ok": all_ok, "checks": report}, indent=2, ensure_ascii=False))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
