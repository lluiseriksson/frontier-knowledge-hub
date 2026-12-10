"""Exact algebraic verifier for equivariant quantum K-theory partition series & Bell gluing (arXiv:2612.09614)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def bell_partitions(n: int) -> list[list[list[int]]]:
    """Generate all set partitions of {0..n-1}."""
    if n == 0:
        return [[]]
    prev = bell_partitions(n - 1)
    out = []
    for part in prev:
        for i in range(len(part)):
            new_p = [blk[:] for blk in part]
            new_p[i].append(n - 1)
            out.append(new_p)
        out.append([blk[:] for blk in part] + [[n - 1]])
    return out


def series_inv_poly(factors: list[list[Fraction]], deg: int) -> list[Fraction]:
    """Exact power-series coefficients up to q^deg of prod_j (1 / (1 - q^{d_j}))."""
    # Compute 1 / (prod factors) by multiplying geometric 1 + q^d + q^{2d} + ... up to deg
    poly = [Fraction(1)] + [Fraction(0)] * deg
    for f in factors:
        # f represents a single monomial term (1 - q^d) -> multiply poly by 1/(1 - q^d) via recurrence
        d = len(f) - 1
        assert f[0] == Fraction(1) and f[d] == Fraction(-1)
        for k in range(d, deg + 1):
            poly[k] += poly[k - d]
    return poly


def p_n_coefficients(n: int, deg: int) -> list[Fraction]:
    """Coefficients of P_n(q) = 1 / prod_{j=2}^n (1 - q^j) up to q^deg (eq:Pn)."""
    factors = []
    for j in range(2, n + 1):
        vec = [Fraction(0)] * (j + 1)
        vec[0] = Fraction(1)
        vec[j] = Fraction(-1)
        factors.append(vec)
    return series_inv_poly(factors, deg)


def partitions_min_part_2(m: int, max_part: int) -> int:
    """Count integer partitions of m into parts in [2..max_part]."""
    dp = [1] + [0] * m
    for part in range(2, max_part + 1):
        for k in range(part, m + 1):
            dp[k] += dp[k - part]
    return dp[m]


def main() -> None:
    checks = 0

    # Check 1: Equivariant K-theory Euler series P_n(q) == sum_{m>=0} p_{>=2,<=n}(m) q^m (eq:Pn)
    for n in (2, 3, 4, 5):
        coeffs = p_n_coefficients(n, deg=12)
        expected = [Fraction(partitions_min_part_2(m, n)) for m in range(13)]
        assert coeffs == expected
        # In particular [q^1] P_n(q) == 0 always (weight-1 part excluded!)
        assert coeffs[1] == Fraction(0)
    checks += 1

    # Check 2: Set-partition gluing sum over Part(J) with signs prod (-1)^{|xi| - 1} = delta_{|J|, 1} Möbius identity! (eq:dilaton_gluing)
    # Sum_{P in Part(J)} (-1)^{n - |P|} (|P|-1)! == 0 (for n >= 2) and sum_{P} prod_{xi in P} (-1)^{|xi|-1} (|xi|-1)! == [n==1] (connectedness Möbius)
    # Wait also check raw Bell partition sizes B_0=1, B_1=1, B_2=2, B_3=5, B_4=15 and Möbius mu_Part(0_hat, 1_hat) = (-1)^{n-1} (n-1)!:
    bell_counts = [len(bell_partitions(n)) for n in range(5)]
    assert bell_counts == [1, 1, 2, 5, 15]
    # Verify exact exponential generating identity sum_{P in Part([n])} prod_{xi in P} (|xi| - 1)! == n! for n=1..4!
    import math
    for n in range(1, 5):
        parts = bell_partitions(n)
        tot = sum(math.prod(math.factorial(len(blk) - 1) for blk in p) for p in parts)
        assert tot == math.factorial(n)
        # Signed Möbius check: sum_{P in Part([n])} (-1)^{|P|-1} (|P|-1)! * 1 == 1 for n>=1? Wait: exp(log(1 + x)) = 1 + x =>
        # Sum_{P in Part([n])} prod_{xi} (-1)^{|xi|-1} (|xi|-1)! == delta_{n, 1}!
        mobius_tot = sum(
            math.prod(((-1) ** (len(blk) - 1)) * math.factorial(len(blk) - 1) for blk in p)
            for p in parts
        )
        assert mobius_tot == (1 if n == 1 else 0)
    checks += 1

    # Check 3: Rational function verification (eq:Pn denominator factorization at q=1/2, n=4: prod_{j=2}^4 (1 - 2^{-j}))
    q = Fraction(1, 2)
    prod_val = Fraction(1)
    for j in range(2, 5):
        prod_val *= (Fraction(1) - q ** j)
    # (1 - 1/4)*(1 - 1/8)*(1 - 1/16) = 3/4 * 7/8 * 15/16 = 315 / 512 => P_4(1/2) = 512 / 315
    assert Fraction(1) / prod_val == Fraction(512, 315)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09614",
        "checks": checks,
        "bell_0_4": bell_counts,
        "p5_coeffs_12": [int(x) for x in p_n_coefficients(5, 12)],
        "p4_at_half": "512/315",
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
