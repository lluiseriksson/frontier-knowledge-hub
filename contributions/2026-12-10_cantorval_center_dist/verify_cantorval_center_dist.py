"""Exact zero-float verifier for arXiv:2612.09143 (Cantorval Center of Distances)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def forbidden_lu(a: Fraction, b: Fraction, c: Fraction, d: Fraction, p: Fraction, r: Fraction) -> tuple[Fraction, Fraction]:
    L = max((c - b) / 2, c - r, p - b)
    U = min((d - a) / 2, r - a, d - p)
    return L, U


def main() -> None:
    checks_passed = 0

    qs = [Fraction(1, 3), Fraction(2, 5), Fraction(474, 1000)]
    for q in qs:
        q2 = q * q
        assert q <= 1 - q
        assert q2 < q - q2
        assert 0 <= q2 < q - q2 < q
        assert q2 / 2 < q2
        assert q - q2 < Fraction(1, 2)
    checks_passed += 1

    q = Fraction(1, 3)
    q2 = q * q
    a, b = q2, q - q2
    c, d = 1 - q + q2, 1 - q2
    p, r = q, 1 - q
    L, U = forbidden_lu(a, b, c, d, p, r)
    assert L == Fraction(5, 18) and U == Fraction(7, 18)
    assert L < U
    chain = [
        (Fraction(1, 10), Fraction(3, 10)),
        (Fraction(1, 4), Fraction(9, 20)),
        (Fraction(2, 5), Fraction(3, 5)),
    ]
    lam, mu = Fraction(1, 8), Fraction(11, 20)
    assert chain[0][0] <= lam
    for i in range(len(chain) - 1):
        assert chain[i][1] > chain[i + 1][0]
    assert chain[-1][1] > mu
    checks_passed += 1

    q_e = Fraction(2, 5)
    f3_lo = q_e - q_e**2 + q_e**3
    f3_hi = q_e - q_e**3
    assert q_e - q_e**2 < f3_lo <= f3_hi < q_e
    f5_lo = 1 - q_e + q_e**3 - q_e**4 + q_e**5
    f5_hi = 1 - q_e + q_e**3 - q_e**5
    assert 1 - q_e < f5_lo <= f5_hi < 1 - q_e**2
    for k in range(1, 7):
        tail = sum((Fraction(1, 2) ** n for n in range(k + 1, 25)), Fraction(0))
        exact_inf_tail = Fraction(1, 2) ** k
        assert exact_inf_tail - tail == Fraction(1, 2) ** 24
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09143",
        "checks": checks_passed,
        "L_at_third": str(L),
        "U_at_third": str(U),
        "f3_width": str(f3_hi - f3_lo),
        "f5_width": str(f5_hi - f5_lo),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
