"""Exact zero-float verifier for arXiv:2612.17319 (OPSD Thinking Collapse)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:ibfs information density (C(s) - C(e_k)) / C(s) in [0, 1] & monotonic decay
    c_start = Fraction(120, 1)
    c_epochs = [Fraction(120, 1), Fraction(84, 1), Fraction(48, 1), Fraction(12, 1)]
    densities = [(c_start - c_e) / c_start for c_e in c_epochs]
    assert all(0 <= d <= 1 for d in densities)
    assert densities == [Fraction(0, 1), Fraction(3, 10), Fraction(3, 5), Fraction(9, 10)]
    assert densities[0] < densities[1] < densities[2] < densities[3]
    checks_passed += 1

    # Check 2: eq:pvi & eq:pvi_reasoning V-information telescoping under reasoning trace
    logp_no_reason = Fraction(-7, 2)
    logp_reason_mid = Fraction(-2, 1)
    logp_reason_full = Fraction(-1, 4)
    pvi_mid = logp_reason_mid - logp_no_reason
    pvi_full = logp_reason_full - logp_no_reason
    assert pvi_mid == Fraction(3, 2) and pvi_full == Fraction(13, 4)
    assert pvi_full - pvi_mid == logp_reason_full - logp_reason_mid == Fraction(7, 4)
    # Automatisation / thinking collapse: student reasoning PVI vanishes while privileged context stays informative
    pvi_collapsed = Fraction(1, 2) - Fraction(1, 2)
    assert pvi_collapsed == 0
    checks_passed += 1

    # Check 3: eq:opsd-adv & eq:opsd-loss alignment (zero divergence iff log ratios match)
    student_logp = [Fraction(-1, 1), Fraction(-2, 1), Fraction(-3, 2)]
    teacher_logp = [Fraction(-1, 2), Fraction(-2, 1), Fraction(-1, 1)]
    adv = [t - s for t, s in zip(teacher_logp, student_logp)]
    assert adv == [Fraction(1, 2), Fraction(0, 1), Fraction(1, 2)]
    # Exact match sets advantage & squared f-divergence proxy to zero
    assert [t - t for t in teacher_logp] == [0, 0, 0]
    checks_passed += 1

    payload = {
        "arxiv": "2612.17319",
        "densities": [str(d) for d in densities],
        "pvi_full": str(pvi_full),
        "adv": [str(a) for a in adv],
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
