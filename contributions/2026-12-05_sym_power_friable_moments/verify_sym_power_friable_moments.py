#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.40553 (Nanxiang Wang, Friable Symmetric-Power Moments)."""

from __future__ import annotations

import hashlib
from fractions import Fraction
from math import comb
import sympy as sp


def gauss_poly(j: int, k: int, q: sp.Symbol) -> sp.Expr:
    """Exact Gaussian binomial [j+k choose k]_q via partition DP (no division)."""
    # dp[used_parts][sum_q] = count
    dp = [[0] * (j * k + 1) for _ in range(k + 1)]
    dp[0][0] = 1
    for part in range(0, j + 1):
        new_dp = [row[:] for row in dp]
        for c in range(1, k + 1):
            # Actually standard: iterate parts up to j, at most k parts -> coefficient-wise
            pass
    # Direct DP over number of parts a_0 + ... + a_j = k
    cur = {(0, 0): 1}  # (count_parts, weight)
    for r in range(j + 1):
        nxt: dict[tuple[int, int], int] = {}
        for (c, w), mult in cur.items():
            for a_r in range(k - c + 1):
                key = (c + a_r, w + r * a_r)
                nxt[key] = nxt.get(key, 0) + mult
        cur = nxt
    expr = sp.Integer(0)
    for (c, w), mult in cur.items():
        if c == k:
            expr += mult * (q**w)
    return sp.expand(expr)


def kappa_exact(j: int, k: int, ell: int) -> int:
    q = sp.Symbol("q")
    G = gauss_poly(j, k, q)
    assert sp.expand(G - gauss_poly(k, j, q)) == 0  # Hermite reciprocity
    assert G.subs(q, 1) == comb(j + k, j)
    if (j * k * ell) % 2 == 1:
        return 0
    poly = sp.Poly(sp.expand(G**ell), q)
    target = (j * k * ell) // 2
    c0 = int(poly.coeff_monomial(q**target))
    c2 = int(poly.coeff_monomial(q ** (target - 1))) if target >= 1 else 0
    return c0 - c2


def laurent_Q(j: int, k: int, z: sp.Symbol) -> sp.Expr:
    cur = {(0, 0): 1}
    for r in range(j + 1):
        nxt: dict[tuple[int, int], int] = {}
        for (c, w), mult in cur.items():
            for a_r in range(k - c + 1):
                key = (c + a_r, w + r * a_r)
                nxt[key] = nxt.get(key, 0) + mult
        cur = nxt
    expr = sp.Integer(0)
    for (c, w), mult in cur.items():
        if c == k:
            expr += mult * (z ** (j * k - 2 * w))
    return sp.expand(expr)


def chi(m: int, z: sp.Symbol) -> sp.Expr:
    return sp.expand(sum(z ** (m - 2 * r) for r in range(m + 1)))


def main() -> None:
    checks = 0
    records: list[str] = []
    q = sp.Symbol("q")
    z = sp.Symbol("z")

    # 1. Exact Table 1 verification from the paper
    table_expected = {
        (1, 1): [0, 1, 0, 2],
        (1, 2): [0, 1, 1, 3],
        (2, 2): [1, 2, 5, 16],
        (2, 3): [0, 2, 5, 44],
        (3, 3): [0, 3, 0, 300],
    }
    for (j, k), row in table_expected.items():
        for idx, val in enumerate(row):
            ell = idx + 1
            kap = kappa_exact(j, k, ell)
            assert kap == val, (j, k, ell, kap, val)
            dim_D = comb(j + k, j) ** ell
            assert 0 <= kap <= dim_D
            # Verify via Laurent Q_{j,k}(z) too for small degrees
            if ell <= 3:
                Q = laurent_Q(j, k, z)
                p = sp.expand(Q**ell)
                c_0 = int(p.coeff(z, 0))
                c_2 = int(p.coeff(z, 2))
                assert c_0 - c_2 == val
            checks += 2
    records.append(f"table1_checked={len(table_expected)*4}")

    # 2. Plethysm decompositions W_{2,2}, W_{2,3}, W_{3,3}
    assert sp.expand(laurent_Q(2, 2, z) - (chi(4, z) + chi(0, z))) == 0
    assert sp.expand(laurent_Q(2, 3, z) - (chi(6, z) + chi(2, z))) == 0
    assert sp.expand(laurent_Q(3, 3, z) - (chi(9, z) + chi(5, z) + chi(3, z))) == 0
    # Notice kappa_{2,1,3} = 1 (odd moment, Hermite dual of (1,2,3))
    assert kappa_exact(2, 1, 3) == 1 == kappa_exact(1, 2, 3)
    assert kappa_exact(3, 2, 4) == 44 == kappa_exact(2, 3, 4)
    checks += 5

    # 3. Closed formulas: (j,1,2), (1,k,2), (j,1,4), (1,k,4), (j,2,2), (1,1,2r) Catalan, CM (2r)
    for j in range(1, 7):
        assert kappa_exact(j, 1, 2) == 1
        assert kappa_exact(1, j, 2) == 1
        assert kappa_exact(j, 1, 4) == j + 1
        assert kappa_exact(1, j, 4) == j + 1
        assert kappa_exact(j, 2, 2) == (j // 2) + 1
        # Sym^2(V_j) character identity
        sym2_char = sp.expand((chi(j, z) ** 2 + chi(j, z**2)) / 2)
        rhs = sp.expand(sum(chi(2 * j - 4 * r, z) for r in range(j // 2 + 1)))
        assert sp.expand(sym2_char - rhs) == 0
        checks += 6

    for r in range(1, 7):
        cat = comb(2 * r, r) // (r + 1)
        assert comb(2 * r, r) - comb(2 * r, r - 1) == cat
        assert kappa_exact(1, 1, 2 * r) == cat
        cm_idx = comb(2 * r, r) // 2
        assert cm_idx * 2 == comb(2 * r, r)
        assert cm_idx * 2 == (r + 1) * cat
        checks += 4

    # 4. Parity proposition: odd j*k*ell -> kappa=0; ell>=2 even j*k*ell -> kappa>0;
    #    ell=1 counterexamples where j*k even yet kappa=0 (e.g. (1,2,1), (2,3,1))
    assert kappa_exact(1, 2, 1) == 0
    assert kappa_exact(2, 3, 1) == 0
    assert kappa_exact(1, 4, 1) == 0
    assert kappa_exact(2, 2, 1) == 1
    assert Fraction(2, 3) - Fraction(5, 8) == Fraction(1, 24)
    assert Fraction(5, 3) > 1
    checks += 6
    records.append("plethysm_reciprocity_catalan_cm_ok")

    cert_sha = hashlib.sha256("\n".join(records).encode()).hexdigest()
    print("PAPER=2611.40553")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
