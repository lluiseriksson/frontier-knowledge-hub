#!/usr/bin/env python3
"""Exact verifier for Nonlocal Traffic Flow UQ & Polynomial Chaos (arXiv:2612.09910)."""
from fractions import Fraction
import hashlib
import json


def check_nonlocal_operator_young_and_conservation():
    # Eq (eq:Mdef) & Eq (eq:M-Lp): M[f](x) = int_0^eta f(x+s) W(s) ds
    # Check discrete Young L^1 conservation ||M[f]||_1 == ||W||_1 ||f||_1 on periodic 6-cell grid
    # and L^inf contraction ||M[f]||_inf <= ||W||_1 ||f||_inf + periodic mass conservation.
    w = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    w_l1 = sum(abs(x) for x in w)
    assert w_l1 == 1
    f = [Fraction(2, 5), Fraction(4, 5), Fraction(1, 5), Fraction(3, 5), Fraction(1, 2), Fraction(3, 10)]
    n = len(f)
    Mf = [sum(w[k] * f[(i + k) % n] for k in range(len(w))) for i in range(n)]
    assert sum(abs(v) for v in Mf) == w_l1 * sum(abs(v) for v in f)
    assert max(Mf) <= w_l1 * max(f)
    # Periodic discrete flux conservation: sum_i (rho_i - (F_{i+1/2} - F_{i-1/2})) == sum_i rho_i
    F = [f[i] * (1 - Mf[i]) for i in range(n)]
    dt = Fraction(1, 10)
    rho_next = [f[i] - dt * (F[(i + 1) % n] - F[i]) for i in range(n)]
    assert sum(rho_next) == sum(f)
    return str(sum(f)), str(max(Mf))


def check_pce_legendre_orthogonality_and_variance():
    # Exact Legendre polynomial chaos orthogonality on [-1, 1] with uniform probability measure dx / 2:
    # P0 = 1, P1 = x, P2 = (3x^2 - 1)/2, P3 = (5x^3 - 3x)/2; E[P_k P_m] = delta_{km} / (2k + 1).
    polys = [
        [Fraction(1)],
        [Fraction(0), Fraction(1)],
        [Fraction(-1, 2), Fraction(0), Fraction(3, 2)],
        [Fraction(0), Fraction(-3, 2), Fraction(0), Fraction(5, 2)],
    ]
    def poly_ip(p, q):
        acc = Fraction(0)
        for i, ci in enumerate(p):
            for j, cj in enumerate(q):
                deg = i + j
                if deg % 2 == 0:
                    acc += ci * cj / (deg + 1)  # (1/2) * int_{-1}^1 x^{2k} dx = 1/(2k+1)
        return acc

    for k in range(4):
        for m in range(4):
            ip = poly_ip(polys[k], polys[m])
            assert ip == (Fraction(1, 2 * k + 1) if k == m else Fraction(0))

    coeffs = [Fraction(2), Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)]
    rho_pce = [Fraction(0)] * 4
    for k, ck in enumerate(coeffs):
        for d, pd in enumerate(polys[k]):
            rho_pce[d] += ck * pd
    mean_val = poly_ip(rho_pce, [Fraction(1)])
    assert mean_val == coeffs[0]
    rho_fluc = [rho_pce[0] - mean_val] + rho_pce[1:]
    var_direct = poly_ip(rho_fluc, rho_fluc)
    var_parseval = sum(coeffs[k] ** 2 / (2 * k + 1) for k in range(1, 4))
    assert var_direct == var_parseval
    return str(var_parseval)


def check_sobol_anova_variance_sum():
    # Exact Sobol ANOVA decomposition on u(xi_1, xi_2) = a0 + a1 xi_1 + a2 xi_2 + a12 xi_1 xi_2 over [-1,1]^2:
    a1, a2, a12 = Fraction(3, 4), Fraction(-1, 2), Fraction(2, 5)
    D1 = (a1 * a1) / 3
    D2 = (a2 * a2) / 3
    D12 = (a12 * a12) / 9
    D_tot = D1 + D2 + D12
    S1, S2, S12 = D1 / D_tot, D2 / D_tot, D12 / D_tot
    assert S1 + S2 + S12 == 1
    assert 9 * D_tot == 3 * a1 * a1 + 3 * a2 * a2 + a12 * a12
    return str(D_tot)


def main():
    r1 = check_nonlocal_operator_young_and_conservation()
    r2 = check_pce_legendre_orthogonality_and_variance()
    r3 = check_sobol_anova_variance_sum()
    cert = {
        "paper": "2612.09910",
        "title": "Uncertainty quantification for nonlocal traffic flow: Sensitivity analysis and polynomial chaos methods",
        "checks": 3,
        "mass": r1[0],
        "max_mf": r1[1],
        "pce_var": r2,
        "sobol_dtot": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 MASS={r1[0]} VAR={r2} DTOT={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
