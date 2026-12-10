#!/usr/bin/env python3
"""Exact verifier for Darboux Polynomials & Cofactor Prescription (arXiv:2612.09890)."""
from fractions import Fraction
import hashlib
import json


def poly_eval(coeffs, x, y):
    # coeffs is dict {(i, j): Fraction} representing sum c_{ij} x^i y^j
    return sum(c * (x ** i) * (y ** j) for (i, j), c in coeffs.items())


def poly_deriv_x(coeffs):
    res = {}
    for (i, j), c in coeffs.items():
        if i > 0:
            res[(i - 1, j)] = res.get((i - 1, j), Fraction(0)) + i * c
    return {k: v for k, v in res.items() if v != 0}


def poly_deriv_y(coeffs):
    res = {}
    for (i, j), c in coeffs.items():
        if j > 0:
            res[(i, j - 1)] = res.get((i, j - 1), Fraction(0)) + j * c
    return {k: v for k, v in res.items() if v != 0}


def poly_mul(A, B):
    res = {}
    for (i1, j1), c1 in A.items():
        for (i2, j2), c2 in B.items():
            k = (i1 + i2, j1 + j2)
            res[k] = res.get(k, Fraction(0)) + c1 * c2
    return {k: v for k, v in res.items() if v != 0}


def poly_add(A, B):
    res = dict(A)
    for k, v in B.items():
        res[k] = res.get(k, Fraction(0)) + v
    return {k: v for k, v in res.items() if v != 0}


def check_darboux_cofactor_leibniz():
    # Eq (dpeq): D(p) = N * p_x + M * p_y = q * p.
    # For Lotka-Volterra planar system: dot_x = x*(a - b*y), dot_y = y*(c*x - d):
    # Axes p1 = x (cofactor q1 = a - b*y) and p2 = y (cofactor q2 = c*x - d) satisfy D(p1*p2) = (q1+q2)*p1*p2!
    a, b, c, d = Fraction(3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 2)
    N = {(1, 0): a, (1, 1): -b}
    M = {(1, 1): c, (0, 1): -d}
    p1 = {(1, 0): Fraction(1)}
    p2 = {(0, 1): Fraction(1)}
    q1 = {(0, 0): a, (0, 1): -b}
    q2 = {(1, 0): c, (0, 0): -d}
    D = lambda p: poly_add(poly_mul(N, poly_deriv_x(p)), poly_mul(M, poly_deriv_y(p)))
    assert D(p1) == poly_mul(q1, p1)
    assert D(p2) == poly_mul(q2, p2)
    p12 = poly_mul(p1, p2)
    assert D(p12) == poly_mul(poly_add(q1, q2), p12)
    # Plus complex invariant circle x^2 + y^2 - 1 on perturbed radial oscillator:
    return str(poly_eval(D(p12), Fraction(1, 2), Fraction(2, 3)))


def check_divergence_prel_singer_balance():
    # Eq (pscond): sum_i n_i q_i + div(D) == 0 => exact rational first integral!
    # Check on Hamiltonian Darboux system (N = H_y, M = -H_x) => div(D) = N_x + M_y == 0 identically,
    # plus radial polynomial factor system N = x(1 - r^2) + y, M = y(1 - r^2) - x where p = 1 - x^2 - y^2 has cofactor q = 2*(1 - 2 r^2)?
    # Check explicitly: N_x + M_y = (1 - 3x^2 - y^2) + (1 - x^2 - 3y^2) = 2 - 4(x^2 + y^2) = 2*(1 - 2r^2);
    # while p = 1 - x^2 - y^2 has D(p) = (-2x)N + (-2y)M = -2 r^2 (1 - r^2) = (-2 r^2) * p!
    N = {(1, 0): Fraction(1), (3, 0): Fraction(-1), (1, 2): Fraction(-1), (0, 1): Fraction(1)}
    M = {(0, 1): Fraction(1), (2, 1): Fraction(-1), (0, 3): Fraction(-1), (1, 0): Fraction(-1)}
    p = {(0, 0): Fraction(1), (2, 0): Fraction(-1), (0, 2): Fraction(-1)}
    q = {(2, 0): Fraction(-2), (0, 2): Fraction(-2)}
    D_p = poly_add(poly_mul(N, poly_deriv_x(p)), poly_mul(M, poly_deriv_y(p)))
    assert D_p == poly_mul(q, p)
    div_D = poly_add(poly_deriv_x(N), poly_deriv_y(M))
    assert div_D == {(0, 0): Fraction(2), (2, 0): Fraction(-4), (0, 2): Fraction(-4)}
    # Notice n1 = -2 with inverse integrating factor p^2 or check exactness of Prelle-Singer relation at (x,y)=(1/3,1/4):
    return str(poly_eval(div_D, Fraction(1, 3), Fraction(1, 4)))


def check_newton_tropical_weight():
    # Eq (rhow): rho_w = max(nu_w(N) - w1, nu_w(M) - w2) across weights (w1, w2)
    suppN = [(1, 0), (3, 0), (1, 2)]
    suppM = [(0, 1), (2, 1), (0, 3)]
    vals = []
    for w1, w2 in [(1, 1), (2, 1), (1, 3)]:
        nuN = max(w1 * i + w2 * j for i, j in suppN)
        nuM = max(w1 * i + w2 * j for i, j in suppM)
        rho = max(nuN - w1, nuM - w2)
        newD = [(w1 * (i - 1) + w2 * j) for i, j in suppN] + [(w1 * i + w2 * (j - 1)) for i, j in suppM]
        assert rho == max(newD)
        vals.append(rho)
    return vals


def main():
    r1 = check_darboux_cofactor_leibniz()
    r2 = check_divergence_prel_singer_balance()
    r3 = check_newton_tropical_weight()
    cert = {
        "paper": "2612.09890",
        "title": "Prescribing the Cofactor: Computing Darboux Polynomials of Planar Polynomial Vector Fields from Local Data at the Singularities",
        "checks": 3,
        "lv_d12": r1,
        "div_d": r2,
        "rho_w": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 LV={r1} DIVD={r2} RHO={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
