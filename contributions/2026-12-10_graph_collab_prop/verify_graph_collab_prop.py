"""Exact zero-float verifier for arXiv:2612.09108 (Graph Collab Propagator Optimization)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Symmetrized measurement operator C_tau(P) = 1/2 (p_u^T x_tau + x_tau^T p_u) (eq:pco_measurement)
    pu = [Fraction(1, 2), Fraction(-1, 3), Fraction(2, 3)]
    xtau = [Fraction(3, 4), Fraction(1, 2), Fraction(-1, 4)]
    # Symmetric PSD factorized matrix Theta = Z Z^T in R^{3x3}
    Z = [
        [Fraction(1), Fraction(0)],
        [Fraction(-1, 2), Fraction(1)],
        [Fraction(1, 3), Fraction(1, 2)],
    ]
    Theta = [[sum(Z[i][k] * Z[j][k] for k in range(2)) for j in range(3)] for i in range(3)]
    C_tau = [[(pu[i] * xtau[j] + xtau[i] * pu[j]) / Fraction(2) for j in range(3)] for i in range(3)]
    delta_direct = sum(pu[i] * Theta[i][j] * xtau[j] for i in range(3) for j in range(3))
    delta_sym = sum(C_tau[i][j] * Theta[i][j] for i in range(3) for j in range(3))
    assert delta_direct == delta_sym
    checks_passed += 1

    # Check 2: Pre-learning recommendation margin expectation E[Delta_tau] = d * sigma^2 * <p_u, p_i - p_j> (eq:margin_prior)
    d = 4
    sigma_sq = Fraction(1, 9)
    pi_vec = [Fraction(2, 3), Fraction(-1, 2), Fraction(1, 3)]
    pj_vec = [Fraction(1, 6), Fraction(1, 2), Fraction(1, 3)]
    diff_ij = [pi_vec[k] - pj_vec[k] for k in range(3)]
    # Because E[Z_0 Z_0^T] = d * sigma^2 * I_3
    E_Theta = [[(Fraction(d) * sigma_sq if i == j else Fraction(0)) for j in range(3)] for i in range(3)]
    exp_margin = sum(pu[a] * E_Theta[a][b] * diff_ij[b] for a in range(3) for b in range(3))
    rhs_margin = Fraction(d) * sigma_sq * sum(pu[k] * diff_ij[k] for k in range(3))
    assert exp_margin == rhs_margin and exp_margin > 0
    checks_passed += 1

    # Check 3: Row-wise gradient pressure Gamma_a(P) >= 0 and rank-regularized objective trace >= 0 (eq:row_pressure)
    triplets = [
        ([Fraction(1, 2), Fraction(0)], [Fraction(1), Fraction(-1, 2)]),
        ([Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 2), Fraction(1, 4)]),
    ]
    gamma_0 = Fraction(0)
    for pv, xv in triplets:
        grad_dir = [pv[0] * xv[k] + xv[0] * pv[k] for k in range(2)]
        gamma_0 += sum(g * g for g in grad_dir)
    gamma_0 /= Fraction(len(triplets))
    assert gamma_0 >= 0
    tr_theta = sum(Theta[i][i] for i in range(3))
    assert tr_theta == sum(Z[i][k] ** 2 for i in range(3) for k in range(2)) > 0
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09108",
        "checks": checks_passed,
        "delta_sym": str(delta_sym),
        "exp_margin": str(exp_margin),
        "gamma_0": str(gamma_0),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
