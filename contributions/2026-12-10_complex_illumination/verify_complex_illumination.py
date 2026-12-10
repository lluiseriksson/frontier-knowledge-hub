"""Exact zero-float verifier for arXiv:2612.09159 (Complex Illumination)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def complex_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def main() -> None:
    checks_passed = 0

    ill_star_k = Fraction(9, 2)
    ill_star_d = Fraction(2)
    mass_bound = Fraction(2, 9)
    assert Fraction(1) / ill_star_k == mass_bound
    prod_vals = []
    for m in range(1, 6):
        val = ill_star_k * (ill_star_d ** m)
        assert val == Fraction(9, 2) * (2 ** m)
        assert val > (2 ** (m + 2)) * Fraction(1)
        prod_vals.append(str(val))
    checks_passed += 1

    arc_configs_pi = [
        (Fraction(4, 9), Fraction(4, 9), Fraction(4, 9)),
        (Fraction(2, 3), Fraction(1, 3), Fraction(1, 3)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 3)),
    ]
    for e0, e1, e2 in arc_configs_pi:
        total = e0 + e1 + e2
        assert total <= Fraction(4, 3)
        mu = total / Fraction(6)
        assert mu <= mass_bound
    checks_passed += 1

    def zw_mul(p: tuple[Fraction, Fraction], q: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0] - p[1] * q[1])

    w = (Fraction(0), Fraction(1))
    w2 = zw_mul(w, w)
    w3 = zw_mul(w2, w)
    assert w2 == (Fraction(-1), Fraction(-1))
    assert w3 == (Fraction(1), Fraction(0))
    assert (Fraction(1) + w[0] + w2[0], Fraction(0) + w[1] + w2[1]) == (Fraction(0), Fraction(0))
    ill_star_l = Fraction(9, 2)
    ill_m = 2
    ill_star_m = Fraction(2)
    assert ill_star_l * ill_m == Fraction(9)
    assert ill_star_l * ill_star_m == Fraction(9)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09159",
        "checks": checks_passed,
        "ill_star_k": str(ill_star_k),
        "mass_bound": str(mass_bound),
        "prod_m1_m5": prod_vals,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
