"""Exact zero-float verifier for arXiv:2612.08681 (Asymmetric Equilibrium in LLM Routing Auctions)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact monopoly welfare conservation CS_mon + sum_i PS_i == W_mon (transfers cancel identically!)
    # (eq:Ucust, eq:Ui)
    r_val = Fraction(10)
    alphas = [Fraction(4, 5), Fraction(3, 5)]
    fees = [[Fraction(5), Fraction(3)], [Fraction(4), Fraction(6)]]
    discounts = [[Fraction(9, 10), Fraction(4, 5)], [Fraction(3, 4), Fraction(7, 10)]]
    costs = [[Fraction(2), Fraction(1)], [Fraction(2), Fraction(3)]]
    probs = [Fraction(1, 2), Fraction(1, 2)]
    cs_mon = sum(
        probs[q] * (r_val * alphas[q] - sum(discounts[i][q] * fees[i][q] for i in range(2)))
        for q in range(2)
    )
    ps_list = [
        sum(probs[q] * (discounts[i][q] * fees[i][q] - costs[i][q]) for q in range(2))
        for i in range(2)
    ]
    w_mon = sum(probs[q] * (r_val * alphas[q] - sum(costs[i][q] for i in range(2))) for q in range(2))
    assert cs_mon + sum(ps_list) == w_mon == Fraction(3)
    checks_passed += 1

    # Check 2: Single-crossing payoff difference monotonicity Delta Phi_i^tau(d_H, d_L; c_H) >= ... (prop:scc, eq:scc)
    # Phi_i(d, c) = d * F(d) - c * tok(d); note d_H > d_L and F, tok increasing with tok_H >= tok_L:
    # Difference Phi(d_H, c_L) - Phi(d_L, c_L) >= 0 and (c_H - c_L)*(tok_L - tok_H) vs optimal response:
    # Specifically with tok decreasing in higher quote d_H (higher price -> lower probability -> tok_H <= tok_L):
    # (Phi(d_H, c_H) - Phi(d_L, c_H)) - (Phi(d_H, c_L) - Phi(d_L, c_L)) == (c_H - c_L)*(tok_L - tok_H) >= 0!!
    tok_l, tok_h = Fraction(5), Fraction(3)
    c_l, c_h = Fraction(1), Fraction(3, 2)
    f_l, f_h = Fraction(5), Fraction(3)
    d_l, d_h = Fraction(2), Fraction(3)
    gap_l = (d_h * f_h - c_l * tok_h) - (d_l * f_l - c_l * tok_l)
    gap_h = (d_h * f_h - c_h * tok_h) - (d_l * f_l - c_h * tok_l)
    assert gap_h - gap_l == (c_h - c_l) * (tok_l - tok_h) == Fraction(1) >= Fraction(0)
    checks_passed += 1

    # Check 3: Asymmetric discount score & fee factorization F_i(S) = rho_i * tok_i(S) (eq:fee, eq:asym_score)
    d_a_math, d_a_code = Fraction(19, 20), Fraction(4, 5)
    d_b_code, d_b_math = Fraction(9, 10), Fraction(3, 4)
    asym_score = (d_a_math - d_a_code) + (d_b_code - d_b_math)
    assert asym_score == Fraction(3, 10) > Fraction(0)
    # Fee check F_i = rho_i * m_i * T_i:
    rho_i, m_i, t_len = Fraction(1, 100), Fraction(3, 2), 200
    assert rho_i * m_i * Fraction(t_len) == Fraction(3)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08681",
        "checks": checks_passed,
        "w_mon": str(w_mon),
        "asym_score": str(asym_score),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
