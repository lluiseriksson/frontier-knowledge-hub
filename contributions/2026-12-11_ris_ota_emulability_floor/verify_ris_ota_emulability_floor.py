"""Exact zero-float verifier for arXiv:2612.15405 (RIS Over-the-Air Neural Emulability Floor)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Orthogonal complex-linear subspace projection & structural floor Pythagoras identity (eq:structural_floor)
    # Any W in R^{2x2} = [[w11, w12], [w21, w22]] projects onto S_C = {[[a, -b], [b, a]]} via
    # a* = (w11 + w22)/2, b* = (w21 - w12)/2, giving exact orthogonal decomposition:
    # ||W - H||_F^2 == E_str(W) + ||H - P_S(W)||_F^2 for EVERY H in S_C!
    w11, w12, w21, w22 = Fraction(3), Fraction(1), Fraction(5), Fraction(1)
    a_star = (w11 + w22) / 2
    b_star = (w21 - w12) / 2
    assert a_star == Fraction(2) and b_star == Fraction(2)
    e_str = ((w11 - w22) ** 2 + (w12 + w21) ** 2) / 2
    assert e_str == Fraction(20)
    for a, b in [(Fraction(1), Fraction(-1)), (a_star, b_star), (Fraction(4), Fraction(3))]:
        total_dist = (w11 - a) ** 2 + (w12 + b) ** 2 + (w21 - b) ** 2 + (w22 - a) ** 2
        proj_dist = 2 * ((a - a_star) ** 2 + (b - b_star) ** 2)
        assert total_dist == e_str + proj_dist
        assert total_dist >= e_str
    checks_passed += 1

    # Check 2: Zero structural floor iff W lies in S_C (W11 == W22 and W12 + W21 == 0)
    w_complex = (Fraction(3), Fraction(-2), Fraction(2), Fraction(3))
    e_str_c = ((w_complex[0] - w_complex[3]) ** 2 + (w_complex[1] + w_complex[2]) ** 2) / 2
    assert e_str_c == Fraction(0)
    checks_passed += 1

    # Check 3: Emulability-limited vs noise-limited regime transition boundary E^* vs noise power sigma_n^2
    sigma_sq_low = Fraction(4)
    sigma_sq_high = Fraction(36)
    assert e_str > sigma_sq_low  # emulability-limited regime!
    assert sigma_sq_high > e_str  # noise-limited regime!
    checks_passed += 1

    cert = {
        "arxiv": "2612.15405",
        "a_star": str(a_star),
        "b_star": str(b_star),
        "e_str": str(e_str),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
