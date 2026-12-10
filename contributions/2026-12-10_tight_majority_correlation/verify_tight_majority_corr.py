"""Exact zero-float verifier for arXiv:2612.09371 (Tight Majority Correlation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math


def main() -> None:
    checks = 0

    # Check 1: lem:ballot ballot count comb(n, j) - comb(n, j - 1) >= 0 for 0 <= j <= n // 2
    for n in [6, 10, 12]:
        for j in range(0, n // 2 + 1):
            c_prev = 0 if j == 0 else math.comb(n, j - 1)
            ballot_j = math.comb(n, j) - c_prev
            assert ballot_j > 0 or (n % 2 == 0 and j == n // 2 and ballot_j >= 0)
            if j >= 1 and 2 * j <= n:
                # Exact algebra: comb(n, j) - comb(n, j-1) = ((n - 2j + 1) / (n - j + 1)) * comb(n, j)
                assert ballot_j * (n - j + 1) == (n - 2 * j + 1) * math.comb(n, j)
    checks += 1

    # Check 2: eq:binomial-parity Lucas parity binom(g + b, b) == 1 mod 2 for g = 2^m and 0 <= b < g
    for m in [1, 2, 3, 4]:
        g = 1 << m
        for b in range(g):
            assert math.comb(g + b, b) % 2 == 1
    checks += 1

    # Check 3: M/B product formula & union-type upper bound 1 - M/B <= d*(g+d)/(n-k+1) <= 2*d*(g+d)/n
    for n, d in [(24, 3), (32, 5), (40, 6)]:
        g = 1
        while g <= d:
            g *= 2
        k = (n - g) // 2
        M = math.comb(n, k - d)
        B = math.comb(n, k)
        ratio = Fraction(M, B)
        prod_form = Fraction(1, 1)
        for i in range(d):
            prod_form *= Fraction(k - (d - 1) + i, n - k + i + 1)
        assert ratio == prod_form
        # Check exact inequality chain 1 - M/B <= d*(g + d)/(n - k + 1) <= 2*d*(g + d)/n
        b1 = Fraction(d * (g + d), n - k + 1)
        b2 = Fraction(2 * d * (g + d), n)
        assert Fraction(1) - ratio <= b1 <= b2
    checks += 1

    payload = {
        "ballot_12_4": math.comb(12, 4) - math.comb(12, 3),
        "ratio_32_5": str(Fraction(math.comb(32, 12 - 5), math.comb(32, 12))),
        "b2_32_5": str(Fraction(2 * 5 * (8 + 5), 32)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
