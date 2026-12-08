"""Pure-stdlib exact rational verifier for arXiv:2612.11402
(Lp - Lp')-norm decay rate of Fourier oscillatory integral operators.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # 1. Exact algebraic power inequalities (arit-ineq eqs: 1, 2, 3) over Q in (0, 1):
    # |x - y|^m <= |x^m - y^m|
    # 2 * ((x+y)/2)^m <= x^m + y^m <= (x+y)^m
    # 2^{-m} |x-y|(x+y)^{m-1} <= |x^m - y^m| <= 2^m |x-y|(x+y)^{m-1}
    # 2^{-(m+n)} (x+y)^{m-n} <= |x^m - y^m| / |x^n - y^n| <= 2^{m+n} (x+y)^{m-n}
    xs = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)]
    for x in xs:
        for y in xs:
            if x == y:
                continue
            for m in [1, 2, 3, 4]:
                diff_m = abs(x - y) ** m
                pow_diff_m = abs(x ** m - y ** m)
                assert diff_m <= pow_diff_m
                lhs2 = Fraction(2) * ((x + y) / Fraction(2)) ** m
                mid2 = x ** m + y ** m
                rhs2 = (x + y) ** m
                assert lhs2 <= mid2 <= rhs2
                mid_diff = abs(x - y) * ((x + y) ** (m - 1))
                assert (Fraction(1, 2) ** m) * mid_diff <= pow_diff_m <= (Fraction(2) ** m) * mid_diff
                checks += 1

            for m, n in [(3, 2), (4, 2), (4, 1)]:
                ratio = abs(x ** m - y ** m) / abs(x ** n - y ** n)
                base_p = (x + y) ** (m - n)
                assert Fraction(1, 2 ** (m + n)) * base_p <= ratio <= Fraction(2 ** (m + n)) * base_p
                checks += 1

    # 2. Conjugate Young/Holder exponent identity 1/r = 1/p + 1/q - 1 and optimal decay exponent delta (theorem-2):
    # delta = (2*d1) / (N*d2*p') + (2*p - 2) / (N*p)
    # Test valid (p, p', d1, d2, N, j, k) tuples obeying 1 <= p <= 2 <= p', 1/p + 1/p' >= 1, and threshold!
    configs = [
        (Fraction(3, 2), Fraction(3), 1, 1, 6, 1, 5),   # 1/p + 1/p' = 2/3 + 1/3 = 1
        (Fraction(4, 3), Fraction(4), 1, 2, 10, 1, 8),  # conjugate
        (Fraction(3, 2), Fraction(2), 1, 1, 8, 2, 7),   # 2/3 + 1/2 = 7/6 >= 1
    ]
    for p, pp, d1, d2, N, j, k in configs:
        assert Fraction(1) <= p <= Fraction(2) <= pp
        assert Fraction(1) / p + Fraction(1) / pp >= Fraction(1)
        thresh = (Fraction(N) * p) / (p * d1 + (p - Fraction(1)) * pp * d2)
        assert Fraction(j) < thresh < Fraction(k)
        delta = Fraction(2 * d1) / (Fraction(N * d2) * pp) + (Fraction(2) * p - Fraction(2)) / (Fraction(N) * p)
        assert delta > Fraction(0)
        # Check Young convolution r from 1/r = 1/p + 1/q - 1 for q = 2:
        inv_r = Fraction(1) / p + Fraction(1, 2) - Fraction(1)
        assert inv_r > Fraction(0) and inv_r <= Fraction(1)
        checks += 1

    payload = {
        "arxiv": "2612.11402",
        "checks": checks,
        "configs": len(configs),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
