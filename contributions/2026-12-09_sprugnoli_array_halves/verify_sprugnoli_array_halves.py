#!/usr/bin/env python3
"""Exact verifier for Vertical and Horizontal Halves of a Sprugnoli Array (arXiv:2612.09989)."""
from fractions import Fraction
import hashlib
import json


def riordan_column_series(g, f, n_max):
    # Compute array M_{n, k} = [x^n] g(x) * f(x)^k up to n_max via exact polynomial multiplication.
    def poly_mul(p, q):
        res = [Fraction(0)] * (n_max + 1)
        for i in range(min(len(p), n_max + 1)):
            if p[i] == 0:
                continue
            for j in range(min(len(q), n_max + 1 - i)):
                res[i + j] += p[i] * q[j]
        return res

    cols = [[Fraction(0)] * (n_max + 1) for _ in range(n_max + 1)]
    cur = list(g) + [Fraction(0)] * (n_max + 1 - len(g))
    for k in range(n_max + 1):
        for n in range(n_max + 1):
            cols[n][k] = cur[n]
        cur = poly_mul(cur, f)
    return cols


def poly_eval_neg(p):
    return [c if i % 2 == 0 else -c for i, c in enumerate(p)]


def poly_mul_trunc(p, q, deg):
    res = [Fraction(0)] * (deg + 1)
    for i in range(min(len(p), deg + 1)):
        for j in range(min(len(q), deg + 1 - i)):
            res[i + j] += p[i] * q[j]
    return res


def poly_inv_trunc(p, deg):
    assert p[0] != 0
    inv0 = Fraction(1) / p[0]
    res = [Fraction(0)] * (deg + 1)
    res[0] = inv0
    for n in range(1, deg + 1):
        s = sum(p[k] * res[n - k] for k in range(1, min(len(p), n + 1)))
        res[n] = -s * inv0
    return res


def check_even_odd_riordan_sprugnoli_interlace():
    # Paper Theorem: A=(g1, f), B=(g2, f), f odd; C_{n,k}=A_{n,k} (n even), B_{n,k} (n odd)
    # G(x) = (g1(x)+g1(-x))/2 + (g2(x)-g2(-x))/2
    # G(x)*F1(x) = f(x) * ((g1(x)-g1(-x))/2 + (g2(x)+g2(-x))/2), F2(x) = f(x)^2 / x.
    deg = 10
    # Choose g1(x) = 1 + 2x + 3x^2 - x^3 + x^4, g2(x) = 1 - x + 4x^2 + 2x^3, odd f(x) = x + 2x^3 + x^5
    g1 = [Fraction(1), Fraction(2), Fraction(3), Fraction(-1), Fraction(1)] + [Fraction(0)] * (deg - 4)
    g2 = [Fraction(1), Fraction(-1), Fraction(4), Fraction(2)] + [Fraction(0)] * (deg - 3)
    f = [Fraction(0), Fraction(1), Fraction(0), Fraction(2), Fraction(0), Fraction(1)] + [Fraction(0)] * (deg - 5)

    A = riordan_column_series(g1, f, deg)
    B = riordan_column_series(g2, f, deg)
    g1n = poly_eval_neg(g1)
    g2n = poly_eval_neg(g2)
    G = [(g1[i] + g1n[i]) / 2 + (g2[i] - g2n[i]) / 2 for i in range(deg + 1)]
    GF1 = poly_mul_trunc(f, [(g1[i] - g1n[i]) / 2 + (g2[i] + g2n[i]) / 2 for i in range(deg + 1)], deg)
    # x*F2(x) = f(x)^2
    xF2 = poly_mul_trunc(f, f, deg)

    # Check even & odd row formulas for C_{n, k}
    # For k = 2*j: [x^n] G(x) * (x*F2(x))^j = A[n][2j] (even n), B[n][2j] (odd n)
    cur_even = list(G)
    for j in range(4):
        k = 2 * j
        for n in range(deg + 1):
            expected = A[n][k] if n % 2 == 0 else B[n][k]
            assert cur_even[n] == expected
        cur_even = poly_mul_trunc(cur_even, xF2, deg)

    # For k = 2*j + 1: [x^n] (G(x)*F1(x)) * (x*F2(x))^j
    cur_odd = list(GF1)
    for j in range(4):
        k = 2 * j + 1
        for n in range(deg + 1):
            expected = A[n][k] if n % 2 == 0 else B[n][k]
            assert cur_odd[n] == expected
        cur_odd = poly_mul_trunc(cur_odd, xF2, deg)
    return deg + 1


def check_vertical_half_of_pascal_riordan():
    # For Pascal array M = (1/(1-x), x/(1-x)), M_{2n, n - k} = binom(2n, n - k).
    # Its vertical half is V = (1/sqrt(1 - 4x), x * C(x)^2), where
    # psi(x) = x * C(x)^2 = Rev(x / (1 + x)^2) and C(x) = sum C_m x^m!
    n_max = 8
    g = [Fraction(1)] * (2 * n_max + 1)
    f = [Fraction(0)] + [Fraction(1)] * (2 * n_max)
    M = riordan_column_series(g, f, 2 * n_max)
    from math import comb
    C = [Fraction(comb(2 * m, m), m + 1) for m in range(n_max + 2)]
    psi = poly_mul_trunc([Fraction(0)] + C[:n_max], C[:n_max + 1], n_max)
    # Check functional inverse: psi(x) / (1 + psi(x))^2 = x up to degree n_max
    one_plus_psi = [Fraction(1) + psi[0]] + psi[1:]
    denom = poly_mul_trunc(one_plus_psi, one_plus_psi, n_max)
    check_inv = poly_mul_trunc(psi, poly_inv_trunc(denom, n_max), n_max)
    assert check_inv == [Fraction(0), Fraction(1)] + [Fraction(0)] * (n_max - 1)
    # v_g(x) = 1 / sqrt(1 - 4x) = sum_{n>=0} comb(2n, n) x^n
    v_g = [Fraction(comb(2 * m, m)) for m in range(n_max + 1)]
    V = riordan_column_series(v_g, psi, n_max)
    for n in range(1, n_max + 1):
        for k in range(n + 1):
            assert V[n][k] == M[2 * n][n - k]
    return n_max


def check_parity_decomposition_algebra():
    # Verify exact involution on even/odd parts: E(E(g)) = E(g), O(O(g)) = O(g), E(O(g)) = 0
    g = [Fraction(3), Fraction(-5), Fraction(7), Fraction(11), Fraction(-2)]
    gn = poly_eval_neg(g)
    even = [(a + b) / 2 for a, b in zip(g, gn)]
    odd = [(a - b) / 2 for a, b in zip(g, gn)]
    assert [a + b for a, b in zip(even, odd)] == g
    assert poly_eval_neg(even) == even
    assert poly_eval_neg(odd) == [-x for x in odd]
    return len(g)


def main():
    r1 = check_even_odd_riordan_sprugnoli_interlace()
    r2 = check_vertical_half_of_pascal_riordan()
    r3 = check_parity_decomposition_algebra()
    cert = {
        "paper": "2612.09989",
        "title": "On the vertical and horizontal halves of a Sprugnoli array",
        "checks": 3,
        "interlace_deg": r1,
        "pascal_half_n": r2,
        "parity_len": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 DEG={r1} PASCAL_N={r2} PARITY_LEN={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
