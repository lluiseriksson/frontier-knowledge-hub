"""Exact zero-float verifier for arXiv:2612.08653 (Base-Preserving Boundary Calibration)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Pairwise Order Preservation: s0(i) - s0(j) > c(i) + c(j) => s(i) > s(j) (Thm 1)
    s0 = [Fraction(20), Fraction(15), Fraction(10), Fraction(6), Fraction(2)]
    c = [Fraction(2), Fraction(1), Fraction(3), Fraction(1), Fraction(1)]
    gates = [Fraction(1, 2), Fraction(1), Fraction(3, 4), Fraction(1, 4), Fraction(1)]
    deltas = [Fraction(-2), Fraction(1), Fraction(-2), Fraction(1), Fraction(1)]
    assert all(Fraction(0) <= g <= Fraction(1) for g in gates)
    assert all(abs(d) <= ci for d, ci in zip(deltas, c))
    s_cal = [s0[idx] + gates[idx] * deltas[idx] for idx in range(5)]
    for i in range(5):
        for j in range(5):
            if s0[i] - s0[j] > c[i] + c[j]:
                assert s_cal[i] - s_cal[j] >= s0[i] - s0[j] - c[i] - c[j] > Fraction(0)
                assert s_cal[i] > s_cal[j]
    checks_passed += 1

    # Check 2: Top-K Boundary Locality (K = 2): if every item in A_u beats every item in B_u by > c(i)+c(j), top-K is invariant (Thm 2)
    base_top_2 = {0, 1}
    below_top_2 = {2, 3, 4}
    # Item 0 vs 2: margin = 10 > 2+3=5; Item 1 vs 2: margin = 5 > 1+3=4; etc.:
    assert all(s0[i] - s0[j] > c[i] + c[j] for i in base_top_2 for j in below_top_2)
    calibrated_top_2 = set(sorted(range(5), key=lambda idx: s_cal[idx], reverse=True)[:2])
    assert calibrated_top_2 == base_top_2
    checks_passed += 1

    # Check 3: Editable Crossing Set: j in B_u enters top-K only if s0(i) - s0(j) <= c(i) + c(j) for some i in A_u (Thm 3)
    s0_tight = [Fraction(10), Fraction(8), Fraction(6)]
    c_tight = [Fraction(2), Fraction(2), Fraction(2)]
    # Here s0[1] - s0[2] = 2 <= 4 (boundary crossing pair!), while s0[0] - s0[2] = 4 <= 4:
    s_tight_cal = [s0_tight[0], s0_tight[1] - Fraction(2), s0_tight[2] + Fraction(2)]
    assert s_tight_cal == [Fraction(10), Fraction(6), Fraction(8)]
    new_top_2 = set(sorted(range(3), key=lambda idx: s_tight_cal[idx], reverse=True)[:2])
    assert 2 in new_top_2
    assert any(s0_tight[i] - s0_tight[2] <= c_tight[i] + c_tight[2] for i in (0, 1))
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08653",
        "checks": checks_passed,
        "s_cal": [str(x) for x in s_cal],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
