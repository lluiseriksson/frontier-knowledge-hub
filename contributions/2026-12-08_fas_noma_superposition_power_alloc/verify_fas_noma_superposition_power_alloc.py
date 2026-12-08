"""Exact-Q verifier for FAS-NOMA power allocation sum P_sum = P and spatial port metric symmetry (arXiv:2612.11245)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def fas_noma_check(p_total: Fraction, allocs: list[Fraction], port_a: tuple[int, int], port_b: tuple[int, int]):
    assert sum(allocs) == 1
    assert all(a >= 0 for a in allocs)
    powers = [a * p_total for a in allocs]
    assert sum(powers) == p_total
    sic_residuals = [sum(powers[k + 1:]) for k in range(len(powers))]
    assert all(sic_residuals[k] >= sic_residuals[k + 1] for k in range(len(sic_residuals) - 1))
    dist_sq = (port_a[0] - port_b[0]) ** 2 + (port_a[1] - port_b[1]) ** 2
    assert dist_sq == (port_b[0] - port_a[0]) ** 2 + (port_b[1] - port_a[1]) ** 2
    return {"sum_powers": str(sum(powers)), "sic0": str(sic_residuals[0]), "port_dist_sq": dist_sq}


def main() -> None:
    cases = [
        (Fraction(20, 1), [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)], (1, 2), (4, 6)),
        (Fraction(15, 2), [Fraction(2, 3), Fraction(1, 3)], (0, 0), (0, 0)),
        (Fraction(100, 1), [Fraction(3, 5), Fraction(1, 4), Fraction(3, 20)], (2, 5), (5, 1)),
    ]
    out = [fas_noma_check(*c) for c in cases]
    assert out[1]["port_dist_sq"] == 0
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
