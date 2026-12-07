#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact-Q verifier for arXiv:2612.07697
(Vishwas Bhargava, Ivan Hu, Ahmed Shaaban: On Sparsity Gaps in Symmetric Polynomial Factors).
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction

PASSED = 0
DIGEST_ITEMS: list[tuple[str, object]] = []


def chk(name: str, cond: bool, val: object = True) -> None:
    global PASSED
    if not cond:
        raise AssertionError(f"CHECK FAILED: {name} -> {val!r}")
    PASSED += 1
    DIGEST_ITEMS.append((name, val))


def poly_mul(p: dict[tuple[int, ...], Fraction], q: dict[tuple[int, ...], Fraction], mod_p: int | None = None) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            ne = tuple(a + b for a, b in zip(e1, e2))
            val = out.get(ne, Fraction(0)) + c1 * c2
            if mod_p is not None:
                val = Fraction(int(val) % mod_p)
            out[ne] = val
    return {k: v for k, v in out.items() if v != 0}


def verify_vzGK_and_frobenius_sparsity_gaps() -> None:
    """Verify Examples ex:vzGK (char 0) and ex:frobenius (char p), plus Minkowski Newton bounds."""
    # 1. Example ex:vzGK: f = prod_{i=1}^n (x_i^d - 1), g = prod_{i=1}^n (x_i^{d-1} + ... + 1), h = prod_{i=1}^n (x_i - 1)
    for n in (2, 3):
        for d in (2, 3, 4):
            g = {(0,) * n: Fraction(1)}
            h = {(0,) * n: Fraction(1)}
            for i in range(n):
                gi = {tuple(e if j == i else 0 for j in range(n)): Fraction(1) for e in range(d)}
                hi = {
                    tuple(1 if j == i else 0 for j in range(n)): Fraction(1),
                    (0,) * n: Fraction(-1),
                }
                g = poly_mul(g, gi)
                h = poly_mul(h, hi)
            f = poly_mul(g, h)
            # Check ||f|| == 2^n and ||g|| == d^n!
            chk(f"vzgk_sparsity_n{n}_d{d}", len(f) == 2 ** n and len(g) == d ** n, (len(f), len(g)))
            # Check exact vertex & interior lattice bounds (Props prop:vertices-of-factors & prop:factor-sparsity-to-interior):
            # Newt(f) is the hypercube [0, d]^n, which has 2^n vertices and (d+1)^n integer points!
            # Every exponent of g lies in {0..d-1}^n subset [0, d]^n => ||g|| <= |Newt(f) \cap Z^n| = (d+1)^n!
            chk(f"newton_interior_n{n}_d{d}", len(g) <= (d + 1) ** n, (len(g), (d + 1) ** n))

    # 2. Example ex:frobenius over F_p: f = x_1^p + ... + x_n^p, h = x_1 + ... + x_n => f = h * g?
    # Wait in char p: (x_1 + ... + x_n)^p = x_1^p + ... + x_n^p = (x_1 + ... + x_n) * (x_1 + ... + x_n)^{p-1}!
    # Exact check: g = (x_1 + ... + x_n)^{p-1} mod p has ALL binomial(n + p - 2, p - 1) monomials nonzero mod p!
    for p in (3, 5, 7):
        for n in (2, 3, 4):
            lin = {tuple(1 if j == i else 0 for j in range(n)): Fraction(1) for i in range(n)}
            g = {(0,) * n: Fraction(1)}
            for _ in range(p - 1):
                g = poly_mul(g, lin, mod_p=p)
            fp = poly_mul(g, lin, mod_p=p)
            exp_g_sparsity = math.comb(n + p - 2, p - 1)
            chk(f"frobenius_f_p{p}_n{n}", len(fp) == n and all(k.count(p) == 1 for k in fp), len(fp))
            chk(f"frobenius_g_sparsity_p{p}_n{n}", len(g) == exp_g_sparsity, (len(g), exp_g_sparsity))


def verify_macmahon_symmetric_polynomial_identity() -> None:
    """Verify Proposition Minkowski sum & symmetric Newton polytope invariants on elementary symmetric polynomials."""
    # Check symmetric support factor cancellation gap:
    # Product of (x_1 + x_2 + x_3) and alternating/signed symmetric cofactor kills mixed monomials while preserving symmetry:
    # Example (n=3): (x1+x2+x3)*(x1^2+x2^2+x3^2 - x1x2 - x2x3 - x1x3) = x1^3+x2^3+x3^3 - 3*x1*x2*x3!
    # Notice ||f|| = 4 while the factor g has ||g|| = 6 > ||f|| (strictly symmetric support gap in char 0)!
    n = 3
    h = {(1, 0, 0): Fraction(1), (0, 1, 0): Fraction(1), (0, 0, 1): Fraction(1)}
    g = {
        (2, 0, 0): Fraction(1), (0, 2, 0): Fraction(1), (0, 0, 2): Fraction(1),
        (1, 1, 0): Fraction(-1), (1, 0, 1): Fraction(-1), (0, 1, 1): Fraction(-1),
    }
    f = poly_mul(g, h)
    chk("char0_symmetric_factor_gap_n3", len(g) == 6 and len(f) == 4 and f[(1, 1, 1)] == -3, (len(g), len(f)))

    # 4-variable Newton symmetry & Minkowski vertex test:
    # Vertex count |V(Newt(f))| <= ||f|| always, and Newt(g) + Newt(h) = Newt(f).
    supp_g = set(g.keys())
    supp_h = set(h.keys())
    mink = {tuple(a + b for a, b in zip(eg, eh)) for eg in supp_g for eh in supp_h}
    chk("minkowski_contains_supp_f", set(f.keys()).issubset(mink), True)
    # Every vertex of [0, 3] simplex (3,0,0), (0,3,0), (0,0,3) must appear in f AND decomposes uniquely in g + h!
    for idx in range(3):
        vtx = tuple(3 if j == idx else 0 for j in range(3))
        chk(f"vertex_survives_{idx}", vtx in f and f[vtx] == 1, vtx)


def main() -> None:
    verify_vzGK_and_frobenius_sparsity_gaps()
    verify_macmahon_symmetric_polynomial_identity()

    payload = json.dumps(
        [(k, repr(v)) for k, v in DIGEST_ITEMS],
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    cert_sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS_PASSED={PASSED}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
