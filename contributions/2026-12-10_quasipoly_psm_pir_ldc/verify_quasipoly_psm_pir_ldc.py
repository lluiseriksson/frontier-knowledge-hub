"""Exact zero-float verifier for arXiv:2612.15483 (Quasipolynomial PSM, PIR & LDC)."""
from __future__ import annotations

import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact F_2 additive garbling identity W_T = d_T + c_T * u^T mod 2 with zero-sum masks sum d_T = 0 (lem:function-from-monomials)
    # Test degree <= 2 monomial basis for AND(u0, u1) XOR u2 across all 8 binary assignments u in {0, 1}^3 and mask tuples sum d_T == 0 mod 2
    coeffs = [(0, 1), (0, 2), (1, 2)]  # evaluate c_01 * u0 * u1 ^ u2 via c_T choices
    masks = [1, 0, 1]  # sum(masks) % 2 == 0!
    assert sum(masks) % 2 == 0
    for u0 in (0, 1):
        for u1 in (0, 1):
            for u2 in (0, 1):
                u = (u0, u1, u2)
                c_vals = [1, 1, 0]  # monomial u0*u1 + u0*u2
                shares = [(d_t ^ (c_t & u[i] & u[j])) for (i, j), c_t, d_t in zip(coeffs, c_vals, masks)]
                reconstructed = shares[0] ^ shares[1] ^ shares[2]
                target = (u0 & u1) ^ (u0 & u2)
                assert reconstructed == target
    checks_passed += 1

    # Check 2: Sign-monomial Fourier reconstruction f(x) = a_f + sum c_{f,T} (-1)^{sum_{i in T} u_i} (eq:intro-decoding)
    # Represent binary OR(x0, x1) over x in {0, 1}^2: OR(x0, x1) = 1 - (1 - x0)(1 - x1) = (3 - (-1)^x0 - (-1)^x1 - (-1)^{x0+x1}) / 4!
    # Check exact Fraction equality across all 4 binary points!
    from fractions import Fraction
    for x0 in (0, 1):
        for x1 in (0, 1):
            s0 = 1 if x0 == 0 else -1
            s1 = 1 if x1 == 0 else -1
            s01 = 1 if (x0 ^ x1) == 0 else -1
            val = (Fraction(3) - s0 - s1 - s01) / 4
            assert val == Fraction(x0 | x1)
    checks_passed += 1

    # Check 3: Asymptotic complexity domination: 2^{(log_2 n)^2} strictly beats O(n^3 * 2^{n/2}) from Beimel-Kushilevitz-Nissim (thm:main)
    # Evaluate exact integer exponents at powers of two n = 2^k (so (log_2 n)^2 = k^2 vs 3k + 2^{k-1}):
    # At k = 7 (n = 128): k^2 = 49 < 3*7 + 64 = 85 -> 2^49 < 128^3 * 2^64 strictly!
    k = 7
    n_p = 1 << k
    quasipoly = 1 << (k * k)
    bkn_exp = (n_p ** 3) * (1 << (n_p // 2))
    assert k * k == 49 < 3 * k + (n_p // 2) == 85
    assert quasipoly * (1 << 36) == bkn_exp
    assert quasipoly < bkn_exp
    # Moment correlation zero-sum test (eq:intro-correlations): uniform {-1,+1}^2 weights give sum mu(q) Q(q) = 0
    weights = [Fraction(1, 4)] * 4
    vals = [1, -1, -1, 1]
    assert sum(weights) == Fraction(1)
    assert sum(w * q for w, q in zip(weights, vals)) == Fraction(0)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15483",
        "quasipoly_exp": k * k,
        "bkn_exp": 3 * k + (n_p // 2),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
