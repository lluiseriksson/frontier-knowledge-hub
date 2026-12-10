"""Exact zero-float verifier for arXiv:2612.09019 (Ranking Query Order Utility)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def utility_u(w: Fraction, m: list[Fraction]) -> Fraction:
    pair_diff = sum(
        abs(m[i] - m[j]) for i in range(len(m)) for j in range(i + 1, len(m))
    )
    return Fraction(1, 2) * w + Fraction(1, 2) * pair_diff


def main() -> None:
    checks_passed = 0

    # Check 1: Exact split-gain identity U(S0) + U(S1) - U(S) == sum_{d0*d1<0} min(|d0|, |d1|) (eq:utility, eq:gain)
    w0, w1 = Fraction(5), Fraction(7)
    m0 = [Fraction(4), Fraction(1), Fraction(3), Fraction(0)]
    m1 = [Fraction(1), Fraction(6), Fraction(2), Fraction(5)]
    m_tot = [a + b for a, b in zip(m0, m1)]

    lhs = utility_u(w0, m0) + utility_u(w1, m1) - utility_u(w0 + w1, m_tot)
    rhs = Fraction(0)
    for i in range(len(m0)):
        for j in range(i + 1, len(m0)):
            d0 = m0[i] - m0[j]
            d1 = m1[i] - m1[j]
            if d0 * d1 < Fraction(0):
                rhs += min(abs(d0), abs(d1))
    assert lhs == rhs
    assert lhs >= Fraction(0)  # Submodularity/convexity gain is always >= 0!
    checks_passed += 1

    # Check 2: Scalar triangle surplus |x| + |y| - |x+y| == 2*min(|x|,|y|) on opposite-sign grid
    for x in (Fraction(-5), Fraction(-1, 2), Fraction(0), Fraction(2), Fraction(7, 3)):
        for y in (Fraction(-4), Fraction(-1, 3), Fraction(0), Fraction(3), Fraction(5, 2)):
            surplus = abs(x) + abs(y) - abs(x + y)
            expected = Fraction(2) * min(abs(x), abs(y)) if x * y < 0 else Fraction(0)
            assert surplus == expected
            assert surplus >= Fraction(0)
    checks_passed += 1

    # Check 3: Lagrangian query cost lower bound (eq:paid, eq:two)
    tau = Fraction(9, 10)
    a0 = Fraction(1, 2)
    delta = Fraction(1, 10)
    lam = Fraction(1, 5)
    c_paid = ((tau - a0) / lam) * (Fraction(1) + delta / (Fraction(1) - a0))
    c_two = (tau - a0) / lam
    assert c_paid > c_two > Fraction(0)
    assert c_paid == Fraction(2) * (Fraction(1) + Fraction(1, 5)) == Fraction(12, 5)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09019",
        "checks": checks_passed,
        "split_gain": str(lhs),
        "c_paid": str(c_paid),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
