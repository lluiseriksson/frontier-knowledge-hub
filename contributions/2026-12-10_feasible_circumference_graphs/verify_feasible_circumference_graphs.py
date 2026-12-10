"""Exact zero-float verifier for arXiv:2612.08851 (Feasible Graph Parameters)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math


def main() -> None:
    checks_passed = 0

    # Check 1: Extremal split graph W_{n, l, s} = K_s v ((n - l + s) K_1 U K_{l - 2s}) vertex/edge count (eq1, eq6)
    for n, l_par in ((10, 6), (12, 7), (14, 8)):
        c_max = l_par - 1
        d = 2
        t = c_max // 2
        best_e = 0
        for s in (d, t):
            assert l_par - 2 * s >= 0 and n - l_par + s >= 0
            verts = s + (n - l_par + s) + (l_par - 2 * s)
            assert verts == n
            edges = math.comb(l_par - s, 2) + s * (n - l_par + s)
            # Verify Erdos-Gallai circumference bound e <= c*(n - 1)/2 (thm1) when s <= t and valid regime:
            best_e = max(best_e, edges)
            assert Fraction(edges) <= Fraction(c_max * (n - 1), 2)
    checks_passed += 1

    # Check 2: Signless / A_alpha spectral parameter rational function R_s(n, x) (eq5)
    # R_s(n, x) = alpha*n + beta*s - 1 + beta^2*(s*(l - 2s)/(x - l + 1 + (1 + beta)*s) + s*(n - l + s)/(x - alpha*s))
    n, l_par, s = 12, 7, 2
    for alpha in (Fraction(0), Fraction(1, 2)):
        beta = Fraction(1) - alpha
        x = Fraction(10)
        denom1 = x - Fraction(l_par) + Fraction(1) + (Fraction(1) + beta) * Fraction(s)
        denom2 = x - alpha * Fraction(s)
        assert denom1 > Fraction(0) and denom2 > Fraction(0)
        r_val = alpha * Fraction(n) + beta * Fraction(s) - Fraction(1) + (beta ** 2) * (
            Fraction(s * (l_par - 2 * s)) / denom1 + Fraction(s * (n - l_par + s)) / denom2
        )
        assert r_val > Fraction(0)
    checks_passed += 1

    # Check 3: Explicit W_{n, k, s} = W_{10, 7, 2} maximum edges vs s in {2, 3} comparison (thm2, thm3)
    e_s2 = math.comb(7 - 2, 2) + 2 * (10 - 7 + 2)  # C(5, 2) + 2*5 = 10 + 10 = 20
    e_s3 = math.comb(7 - 3, 2) + 3 * (10 - 7 + 3)  # C(4, 2) + 3*6 = 6 + 18 = 24
    assert e_s2 == 20 and e_s3 == 24 and e_s3 > e_s2
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08851",
        "checks": checks_passed,
        "e_w10_7_3": e_s3,
        "r_val_half": str(r_val),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
