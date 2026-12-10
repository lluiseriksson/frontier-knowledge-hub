"""Exact zero-float verifier for arXiv:2612.09061 (Elephant Random Walk Escape)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def erw_prob_plus(a: Fraction, n: int, s_n: int) -> Fraction:
    return Fraction(1, 2) * (Fraction(1) + a * Fraction(s_n, n))


def main() -> None:
    checks_passed = 0

    # Check 1: Reflection transition symmetry p_n^+(-y) == p_n^-(y) & unit probability sum (lem:symmetry, eq:transition)
    a = Fraction(3, 4)  # superdiffusive regime 1/2 < a < 1
    for n in range(1, 8):
        for s_n in range(-n, n + 1, 2):
            p_plus_pos = erw_prob_plus(a, n, s_n)
            p_minus_neg = Fraction(1) - erw_prob_plus(a, n, -s_n)
            assert p_plus_pos == p_minus_neg
            assert Fraction(0) <= p_plus_pos <= Fraction(1)
    checks_passed += 1

    # Check 2: Martingale normalization recursion A_{m+1} = A_m * (1 + a/m) & increment bound |M_{m+1} - M_m| <= (1+a)/A_{m+1} (eq:incr)
    A = [Fraction(1)]
    for m in range(1, 10):
        A.append(A[-1] * (Fraction(1) + a / Fraction(m)))
    # Check martingale drift identity E[S_{m+1}/A_{m+1} | F_m] == S_m / A_m:
    # (S_m + E[X_{m+1}|F_m]) / A_{m+1} = S_m*(1 + a/m) / (A_m*(1 + a/m)) = S_m / A_m!
    m_test = 5
    s_test = 3
    cond_exp_x = Fraction(2) * erw_prob_plus(a, m_test, s_test) - Fraction(1)
    assert cond_exp_x == a * Fraction(s_test, m_test)
    assert (Fraction(s_test) + cond_exp_x) / A[m_test] == Fraction(s_test) / A[m_test - 1]
    # Bounded increment check over both X_{m+1} in {+1, -1}
    for x_next in (Fraction(1), Fraction(-1)):
        incr = abs(x_next - cond_exp_x) / A[m_test]
        assert incr <= (Fraction(1) + a) / A[m_test]
    checks_passed += 1

    # Check 3: Moment-growth regime crossing r'/a vs 2*r' + 1 - 2*a across 1/2 < a < 1
    # r'/a >= 2*r' + 1 - 2*a <=> r'*(1 - 2*a)/a <= ... wait check r'/a - (2*r' + 1 - 2*a) = (1 - 2*a)*(r' - a)/a? Let's test!
    # Check identity: r'/a - (2*r' + 1 - 2*a) = ((1 - 2*a)*(r' - a)) / a!
    # Wait: ((1 - 2a)(r' - a))/a = (r' - a - 2a r' + 2a^2)/a = r'/a - 1 - 2r' + 2a = r'/a - (2r' + 1 - 2a)!!
    for r_prime in (Fraction(1, 2), Fraction(3, 4), Fraction(2)):
        lhs = r_prime / a - (Fraction(2) * r_prime + Fraction(1) - Fraction(2) * a)
        rhs = ((Fraction(1) - Fraction(2) * a) * (r_prime - a)) / a
        assert lhs == rhs
        # Since 1/2 < a < 1 => 1 - 2*a < 0, lhs >= 0 iff r' <= a!
        if r_prime <= a:
            assert lhs >= 0
        else:
            assert lhs < 0
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09061",
        "checks": checks_passed,
        "A_5": str(A[5]),
        "cond_exp_x": str(cond_exp_x),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
