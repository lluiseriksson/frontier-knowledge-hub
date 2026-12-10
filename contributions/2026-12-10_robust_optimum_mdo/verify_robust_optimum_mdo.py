"""Exact zero-float verifier for arXiv:2612.08453 (Single-Loop Bayesian Robust MDO)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Surrogate robust objective variance identity s^2 = sum w_j mu_j^2 - m^2 >= 0 (eq:surrogate_robust_objective)
    weights = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    assert sum(weights) == Fraction(1)
    mus = [Fraction(4), Fraction(7), Fraction(10)]
    m_k = sum(w * mu for w, mu in zip(weights, mus))
    s_k_sq = sum(w * mu * mu for w, mu in zip(weights, mus)) - m_k * m_k
    # Exact non-negative pairwise identity: s^2 = (1/2) * sum_{i,j} w_i w_j (mu_i - mu_j)^2
    pairwise = Fraction(1, 2) * sum(
        weights[i] * weights[j] * (mus[i] - mus[j]) ** 2
        for i in range(len(weights))
        for j in range(len(weights))
    )
    assert s_k_sq == pairwise > 0
    assert s_k_sq == Fraction(549, 100)
    checks_passed += 1

    # Check 2: Analytical robust objective & penalized fuel check (eq:analytical_F, eq:oas_penalized_fuel)
    xs = [Fraction(7, 10), Fraction(4, 5), Fraction(9, 10)]
    us = [Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)]
    analytic_terms = [
        Fraction(1, 2) * u * (x - Fraction(7, 10)) ** 2 + Fraction(1, 10) * (u * u - Fraction(1, 3))
        for x, u in zip(xs, us)
    ]
    assert analytic_terms[0] == Fraction(-1, 120)
    rho_fail = Fraction(50)
    m_fuel = Fraction(1200)
    g_fail = Fraction(3, 10)
    penalized = m_fuel + rho_fail * (max(Fraction(0), g_fail) ** 2)
    assert penalized == Fraction(1200) + Fraction(9, 2) == Fraction(2409, 2)
    checks_passed += 1

    # Check 3: Expected improvement REI sample realizations & monotonicity (eq:surrogate_robust_optimum, eq:rei)
    v_k = Fraction(17, 2)
    v_next_samples = [Fraction(8), Fraction(17, 2), Fraction(15, 2), Fraction(9)]
    rei_weights = [Fraction(1, 4)] * 4
    rei = sum(w * max(v_k - v_n, Fraction(0)) for w, v_n in zip(rei_weights, v_next_samples))
    assert rei == Fraction(3, 8) > 0
    checks_passed += 1

    cert = {
        "arxiv": "2612.08453",
        "m_k": str(m_k),
        "s_k_sq": str(s_k_sq),
        "penalized": str(penalized),
        "rei": str(rei),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
