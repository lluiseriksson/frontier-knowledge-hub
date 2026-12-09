"""Exact-Q verifier for arXiv:2612.10553 (Mahler coefficients & Morita p-adic Gamma)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def check_mahler_difference_identity() -> dict:
    # From eq:mahler_coeff: c_m(f) = sum_{k=0}^m (-1)^{m-k} binom(m, k) f(k), and c_{m+1}(f) = c_m(Delta f)
    def f(k: int) -> Fraction:
        return Fraction(k * k * k - 2 * k + 5, 3)

    def delta_f(k: int) -> Fraction:
        return f(k + 1) - f(k)

    def mahler_c(fn, m: int) -> Fraction:
        return sum(((-1) ** (m - k)) * math.comb(m, k) * fn(k) for k in range(m + 1))

    for m in range(6):
        assert mahler_c(f, m + 1) == mahler_c(delta_f, m)
    assert mahler_c(f, 4) == 0  # cubic polynomial has 4th forward difference 0
    return {"checked_orders": 6, "c3_f": str(mahler_c(f, 3))}


def check_morita_padic_gamma_unit() -> dict:
    # From eq: Gamma_p(a) = (-1)^a prod_{0<i<a, p not| i} i; for p=5, a=1..6 none divisible by 5 wait a=6 skips 5!
    def gamma_p(p: int, a: int) -> int:
        prod = (-1) ** a
        for i in range(1, a):
            if i % p != 0:
                prod *= i
        return prod

    p = 5
    g5 = gamma_p(p, 5)  # (-1)^5 * 1*2*3*4 = -24
    g6 = gamma_p(p, 6)  # (-1)^6 * 1*2*3*4 = +24
    assert g5 == -24 and g6 == 24
    assert g6 == -g5  # functional reflection at p | (a-1): i = p skipped so Gamma_p(6) = -Gamma_p(5)
    assert g5 % p != 0 and g6 % p != 0
    return {"Gamma_5_5": g5, "Gamma_5_6": g6}


def check_binomial_gap_dimension() -> dict:
    # From eq: D := binom(3p-1, p-1) - binom(2p-1, p-1)
    gaps = {}
    for p in [2, 3, 5, 7]:
        d = math.comb(3 * p - 1, p - 1) - math.comb(2 * p - 1, p - 1)
        assert d > 0
        gaps[str(p)] = d
    return {"gaps": gaps}


def main() -> None:
    c1 = check_mahler_difference_identity()
    c2 = check_morita_padic_gamma_unit()
    c3 = check_binomial_gap_dimension()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
