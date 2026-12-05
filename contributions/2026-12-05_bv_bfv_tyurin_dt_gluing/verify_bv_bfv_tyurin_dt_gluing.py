#!/usr/bin/env python3
"""Exact integer and symbolic verification for arXiv:2612.00032 (Moshayedi BV-BFV / DT)."""

from __future__ import annotations

import hashlib
import sympy as sp


def macmahon_power_coeffs(c: int, deg_max: int) -> list[int]:
    """Return exact integer coefficients of M(-q)^c = prod_{k>=1} (1 - (-q)^k)^(-c*k) up to q^deg_max."""
    # Exact polynomial multiplication in Z[q] mod q^(deg_max + 1)
    coeffs = [0] * (deg_max + 1)
    coeffs[0] = 1
    q = sp.Symbol("q")
    poly = sp.Integer(1)
    for k in range(1, deg_max + 1):
        sign = (-1) ** k
        # Expand (1 - sign * q^k)^(-c*k) truncated at q^deg_max
        exp_val = -c * k
        # Binomial series valid for all integer exp_val: sum_{m>=0} binom(exp_val, m) (-sign * q^k)^m
        factor = sp.Integer(0)
        m = 0
        while m * k <= deg_max:
            factor += sp.binomial(exp_val, m) * ((-sign) ** m) * q ** (m * k)
            m += 1
        poly = sp.expand(poly * factor)
        poly = sum(poly.coeff(q, d) * q**d for d in range(deg_max + 1))
    return [int(sp.Poly(poly, q).coeff_monomial(q**d)) if d > 0 else int(poly.subs(q, 0)) for d in range(deg_max + 1)]


def vertex_local_term(lam: list[tuple[int, int]], a: sp.Symbol, b: sp.Symbol, c: sp.Symbol) -> sp.Expr:
    q_lam = sum(b**j * c**k for (j, k) in lam)
    q_lam_bar = sum(b ** (-j) * c ** (-k) for (j, k) in lam)
    q_expr = q_lam / (1 - a)
    q_bar = q_lam_bar / (1 - 1 / a)
    return sp.together(q_expr - q_bar / (a * b * c) + q_expr * q_bar * (1 - a) * (1 - b) * (1 - c) / (a * b * c))


def t_lambda_hilb(lam: list[tuple[int, int]], b: sp.Symbol, c: sp.Symbol) -> sp.Expr:
    q_lam = sum(b**j * c**k for (j, k) in lam)
    q_lam_bar = sum(b ** (-j) * c ** (-k) for (j, k) in lam)
    return sp.together(q_lam + q_lam_bar / (b * c) - q_lam * q_lam_bar * (1 - b) * (1 - c) / (b * c))


def main() -> None:
    checks = 0
    records: list[str] = []

    # 1. Exact Euler characteristics via Chern classes of smooth hypersurfaces X_d in P^4
    h = sp.Symbol("h")
    for d, expected_chi in ((4, -56), (5, -200)):
        c_hyp = sp.series((1 + h) ** 5 / (1 + d * h), h, 0, 5).removeO()
        # Top Chern class integrated on [X_d] = d * [H^3]
        chi_val = int(d * sp.Poly(c_hyp, h).coeff_monomial(h**3))
        assert chi_val == expected_chi
        checks += 1
        records.append(f"hyp_d={d}:chi={chi_val}")

    # K3 surface S = Q \cap H in P^3 of degree 4: chi = 24
    c_k3 = sp.series((1 + h) ** 4 / (1 + 4 * h), h, 0, 4).removeO()
    chi_k3 = int(4 * sp.Poly(c_k3, h).coeff_monomial(h**2))
    assert chi_k3 == 24
    checks += 1

    # Curve C = S \cap F_5: deg = 20, K_C = O_C(5) => 2g - 2 = 100 => g = 51, chi(C) = -100
    deg_c = 4 * 5
    two_g_minus_2 = 5 * deg_c
    g_c = two_g_minus_2 // 2 + 1
    chi_c = 2 - 2 * g_c
    assert deg_c == 20 and g_c == 51 and chi_c == -100
    checks += 1

    # Both Tyurin small resolutions for quintic (Ex 2.13)
    chi_p3 = 4
    chi_bl_p3 = chi_p3 + chi_c  # 4 - 100 = -96
    chi_bl_q = -56 + chi_c    # -156
    tyurin_1 = -56 + chi_bl_p3 - 2 * chi_k3
    tyurin_2 = chi_p3 + chi_bl_q - 2 * chi_k3
    assert tyurin_1 == -200 and tyurin_2 == -200
    checks += 2
    records.append(f"quintic_tyurin={tyurin_1},{tyurin_2}")

    # 2. Exact degree-0 quintic DT series M(-q)^(-200) up to q^8
    m_quintic = macmahon_power_coeffs(-200, 8)
    assert m_quintic[0] == 1
    # Check q^1: (1 + q)^(-200) -> wait: M(-q) has factor (1 - (-q)^1)^(-1) = (1 + q)^(-1),
    # so M(-q)^(-200) has factor (1 + q)^(+200) -> coeff of q^1 is +200!
    assert m_quintic[1] == 200
    # coeff of q^2: from (1+q)^200 we get binom(200,2)=19900, and from (1-q^2)^(+400) we get -400 => 19500
    assert m_quintic[2] == 19500
    checks += 3
    records.append(f"quintic_dt_q0_4={m_quintic[:5]}")

    # 3. Resolved conifold DT series M(-q)^2 * prod_{k>=1} (1 - (-q)^k Q)^k to q^5, Q^3
    m_con0 = macmahon_power_coeffs(2, 6)
    assert m_con0[:5] == [1, -2, 7, -18, 47]
    q, Q = sp.symbols("q Q")
    con_q0 = sum(m_con0[i] * q**i for i in range(6))
    prod_term = sp.Integer(1)
    for k in range(1, 6):
        prod_term = sp.expand(prod_term * (1 - (-q) ** k * Q) ** k)
    con_series = sp.expand(con_q0 * prod_term)
    # Check degree Q^1 through q^2: (+q - 2q^2)(1 - 2q) = +q - 4q^2
    p_q1 = sp.Poly(sp.Poly(con_series, Q).coeff_monomial(Q), q)
    assert int(p_q1.coeff_monomial(q)) == 1
    assert int(p_q1.coeff_monomial(q**2)) == -4
    checks += 3
    records.append(f"conifold_Q0={m_con0[:5]}")

    # 4. Exact MNOP vertex rational identity for straight crossings (Rem 3.8)
    a, b, c = sp.symbols("a b c")
    partitions = [
        [(0, 0)],
        [(0, 0), (1, 0)],
        [(0, 0), (0, 1)],
        [(0, 0), (1, 0), (0, 1)],
        [(0, 0), (1, 0), (2, 0), (0, 1)],
    ]
    for lam in partitions:
        v_0 = vertex_local_term(lam, a, b, c)
        v_1 = vertex_local_term(lam, 1 / a, b, c)
        t_lam = t_lambda_hilb(lam, b, c)
        assert sp.simplify(v_0 - t_lam / (1 - a)) == 0
        assert sp.simplify(v_1 - t_lam / (1 - 1 / a)) == 0
        assert sp.simplify(v_0 + v_1 - t_lam) == 0
        checks += 3
    records.append(f"mnop_partitions={len(partitions)}")

    payload = "\n".join(records)
    cert_sha = hashlib.sha256(payload.encode()).hexdigest()
    print("PAPER=2612.00032")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
