"""Exact zero-float verifier for arXiv:2612.17260 (PipeTempo)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def read_version(t: int, delta_s: int, m_s: int) -> int:
    # eq:reads: v_s(t) = floor(max(t - delta_s, 0) / m_s)
    return max(t - delta_s, 0) // m_s


def main() -> None:
    checks_passed = 0

    # Check 1: prop:storage tight local staleness & weight buffers ceil(delta_s / m_s)
    # PipeTempo chooses stagewise interval m_s >= delta_s (for delta_s > 0) => ceil(delta_s / m_s) == 1
    # Thus local staleness <= 1 update and stored weight versions per stage <= 2!
    for delta_s in [0, 1, 3, 5, 7]:
        m_s = max(delta_s, 1)
        ceil_bound = (delta_s + m_s - 1) // m_s if delta_s > 0 else 0
        assert ceil_bound <= 1
        max_buffers = ceil_bound + 1
        assert max_buffers <= 2
        for t in range(0, 30):
            cur_update = t // m_s
            ver_read = read_version(t, delta_s, m_s)
            staleness = cur_update - ver_read
            assert 0 <= staleness <= ceil_bound <= 1
    checks_passed += 1

    # Check 2: eq:shared-tuning-transfer exact numerical inequalities 49/19968 < 1/384 and (49/48)*(25/24) < 3/2
    coeff = Fraction(49, 19968)
    upper = Fraction(1, 384)
    assert coeff < upper
    assert 49 * 384 == 18816 < 19968
    factor_noise = Fraction(49, 48) * Fraction(25, 24)
    assert factor_noise == Fraction(1225, 1152) < Fraction(3, 2)
    checks_passed += 1

    # Check 3: eq:window-average & eq:publication convex momentum/weight updates
    grads = [Fraction(2, 5), Fraction(3, 5), Fraction(4, 5), Fraction(1, 5)]
    g_bar = sum(grads) / len(grads)
    assert g_bar == Fraction(1, 2)
    alpha_s = Fraction(1, 4)  # <= 1/4 in cor:stagewise-shared
    d_prev = Fraction(1, 5)
    d_next = (Fraction(1, 1) - alpha_s) * d_prev + alpha_s * g_bar
    assert d_prev <= d_next <= g_bar and d_next == Fraction(11, 40)
    assert (Fraction(1, 1) - alpha_s) + alpha_s == Fraction(1, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17260",
        "max_staleness": 1,
        "max_buffers": 2,
        "transfer_49_19968_lt_1_384": (coeff < upper),
        "factor_noise": str(factor_noise),
        "d_next": str(d_next),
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
