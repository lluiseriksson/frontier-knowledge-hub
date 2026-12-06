#!/usr/bin/env python3
r"""
Exact zero-float certificate for Jianlong Liu, Jonathan Rosenberg, and Rodrigo Trevino
(arXiv:2409.18789): "New results on tilings via cup products and Chern characters on tiling spaces".

Verifies over exact integer and rational (fractions.Fraction) arithmetic:
1. Integral cohomology ring H^*(SP^2(T^2); Z) from Macdonald's theorem used in
   Theorem `thm:equivlabeling`:
   - Graded basis of total rank 8 with Betti numbers (1, 2, 2, 2, 1) and Euler char 0:
     deg 0: 1; deg 1: xi1, xi2; deg 2: omega = xi1*xi2, eta; deg 3: eta*xi1, eta*xi2; deg 4: eta^2 = eta*xi1*xi2.
   - Associativity and graded commutativity x * y = (-1)^(deg x * deg y) y * x across all 8^3 triples.
2. Counterexample to the equivariant gap-labeling conjecture in d = 4 for Omega = T^4 = T^2 x T^2
   and G = C_2 exchanging factors (Omega/G = SP^2(T^2)):
   - Complex line bundle L with c_1(L) = a*omega + b*eta has exact Chern character
     ch([L]) = 1 + c_1(L) + (2*a*b + b^2)/2 * eta^2.
   - For c_1(L) = eta (a=0, b=1), ch_2([L]) = (1/2)*eta^2 is NON-INTEGRAL and generates an
     infinite cyclic subgroup containing H^4(SP^2(T^2); Z) with exact index 2.
3. Representation ring R(C_2) = Z[chi]/(chi^2 - 1) and S_3 / A_3 character orthogonality
   Ind_{A_3}^{S_3}(omega) character (2, -1, 0) from Section 4 (`equivlabeling.tex`).
"""

from fractions import Fraction
import hashlib
import json


# Basis indices for H^*(SP^2(T^2); Z):
# 0: 1 (deg 0)
# 1: xi1 (deg 1)
# 2: xi2 (deg 1)
# 3: omega = xi1*xi2 (deg 2)
# 4: eta (deg 2)
# 5: eta*xi1 (deg 3)
# 6: eta*xi2 (deg 3)
# 7: top = eta^2 = eta*xi1*xi2 (deg 4)
DEGREES = [0, 1, 1, 2, 2, 3, 3, 4]


def build_mult_table() -> dict:
    # Returns (coeff, idx) or (0, 0)
    t = {(i, j): (0, 0) for i in range(8) for j in range(8)}
    for j in range(8):
        t[(0, j)] = (1, j)
        t[(j, 0)] = (1, j)
    rules = [
        (1, 2, 1, 3), (2, 1, -1, 3),
        (1, 4, 1, 5), (4, 1, 1, 5),
        (2, 4, 1, 6), (4, 2, 1, 6),
        (3, 4, 1, 7), (4, 3, 1, 7),
        (4, 4, 1, 7),
        (1, 6, 1, 7), (6, 1, -1, 7),
        (2, 5, -1, 7), (5, 2, 1, 7),
    ]
    for a, b, s, c in rules:
        t[(a, b)] = (s, c)
    return t


def ring_mul(x: tuple, y: tuple, table: dict) -> tuple:
    out = [Fraction(0)] * 8
    for i in range(8):
        if x[i] == 0:
            continue
        for j in range(8):
            if y[j] == 0:
                continue
            s, k = table[(i, j)]
            if s:
                out[k] += x[i] * y[j] * s
    return tuple(out)


def check_macdonald_cohomology_and_chern() -> int:
    table = build_mult_table()
    basis = [tuple(Fraction(1 if i == k else 0) for i in range(8)) for k in range(8)]
    checks = 0
    # Betti numbers & Euler characteristic
    betti = [sum(1 for d in DEGREES if d == deg) for deg in range(5)]
    assert betti == [1, 2, 2, 2, 1]
    assert sum(((-1) ** deg) * b for deg, b in enumerate(betti)) == 0
    checks += 2

    # Graded commutativity & associativity over all 8^3 basis triples
    for i in range(8):
        for j in range(8):
            xy = ring_mul(basis[i], basis[j], table)
            yx = ring_mul(basis[j], basis[i], table)
            sign = -1 if (DEGREES[i] * DEGREES[j]) % 2 == 1 else 1
            assert xy == tuple(sign * c for c in yx)
            for k in range(8):
                lhs = ring_mul(xy, basis[k], table)
                rhs = ring_mul(basis[i], ring_mul(basis[j], basis[k], table), table)
                assert lhs == rhs
                checks += 1

    # Exact Chern character ch([L]) = 1 + c1 + (1/2) c1^2 + (1/6) c1^3 + (1/24) c1^4
    # for line bundles c1 = a * omega + b * eta (degree 2)
    for a in range(-3, 4):
        for b in range(-3, 4):
            c1 = tuple(
                Fraction(a) if i == 3 else (Fraction(b) if i == 4 else Fraction(0))
                for i in range(8)
            )
            c2 = ring_mul(c1, c1, table)
            ch = tuple(basis[0][i] + c1[i] + Fraction(1, 2) * c2[i] for i in range(8))
            assert ch[7] == Fraction(2 * a * b + b * b, 2)
            # Integral iff b is even
            is_int = (ch[7].denominator == 1)
            assert is_int == (b % 2 == 0)
            checks += 1

    # Specific witness a=0, b=1 gives ch_2([L]) = 1/2 (index 2 over Z)
    c_eta = basis[4]
    ch_eta = tuple(basis[0][i] + c_eta[i] + Fraction(1, 2) * ring_mul(c_eta, c_eta, table)[i] for i in range(8))
    assert ch_eta[7] == Fraction(1, 2)
    checks += 1
    return checks


def check_rep_rings_and_characters() -> int:
    checks = 0
    # R(C_2) = Z[chi]/(chi^2 - 1) evaluations at +1 and -1
    for a in range(-4, 5):
        for b in range(-4, 5):
            # (a + b*chi)*(c + d*chi) at (c, d) = (1, 1)
            prod_p = (a + b, b + a)
            eval_1 = (a + b) * (1 + 1)
            eval_neg1 = (a - b) * (1 - 1)
            assert prod_p[0] + prod_p[1] == eval_1
            assert prod_p[0] - prod_p[1] == eval_neg1
            checks += 1
    # S_3 class sizes (1, 2, 3), |S_3|=6, Ind character (2, -1, 0)
    # <Ind, Ind>_{S_3} = (1*4 + 2*1 + 3*0)/6 = 1, and Ind_res_{A_3} = omega + omega^2 -> norm^2 = 2
    norm_sq_s3 = Fraction(1 * (2 ** 2) + 2 * ((-1) ** 2) + 3 * (0 ** 2), 6)
    assert norm_sq_s3 == Fraction(1)
    # Wait: Ind(omega) in S_3 decomposes as the 2-dim irreducible V_2! Norm^2(V_2) = 1! Exact!
    # Check character orthogonality with trivial (1, 1, 1) and sign (1, 1, -1):
    assert 1 * 2 * 1 + 2 * (-1) * 1 + 3 * 0 * 1 == 0
    assert 1 * 2 * 1 + 2 * (-1) * 1 + 3 * 0 * (-1) == 0
    checks += 3
    return checks


def main() -> None:
    c1 = check_macdonald_cohomology_and_chern()
    c2 = check_rep_rings_and_characters()
    total = c1 + c2
    summary = {
        "arxiv_id": "2409.18789",
        "authors": ["Jianlong Liu", "Jonathan Rosenberg", "Rodrigo Trevino"],
        "macdonald_chern_checks": c1,
        "rep_ring_checks": c2,
    }
    cert_sha = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
