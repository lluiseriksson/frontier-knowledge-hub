#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10211 (Finite-Sample Feature
Recovery and Gradient-Aligned Activation Steering of Personas).
"""

import hashlib
import json
from fractions import Fraction


def dot(u, v):
    return sum(ui * vi for ui, vi in zip(u, v))


def main() -> None:
    # 1. Exact lem:pair-cancellation & eq:paired-from-superposition:
    #    x_i^\pm = c_i + alpha_i^\pm * v_0 + eta_i^\pm => x_i^+ - x_i^- = a_i * v_0 + zeta_i
    #    Shared nuisance c_i cancels identically for every contrastive pair!
    v0 = [Fraction(3, 5), Fraction(4, 5), Fraction(0)]
    assert dot(v0, v0) == 1
    c_shared = [
        [Fraction(7, 3), Fraction(-5, 2), Fraction(11, 4)],
        [Fraction(-3, 4), Fraction(2, 5), Fraction(9, 7)],
        [Fraction(1, 6), Fraction(8, 3), Fraction(-4, 5)],
        [Fraction(5, 8), Fraction(-1, 3), Fraction(2, 9)],
    ]
    a_coeffs = [Fraction(4, 5), Fraction(6, 5), Fraction(7, 10), Fraction(9, 10)]
    zetas = [
        [Fraction(1, 10), Fraction(-3, 20), Fraction(1, 5)],
        [Fraction(-1, 10), Fraction(1, 20), Fraction(-1, 10)],
        [Fraction(1, 20), Fraction(1, 10), Fraction(-1, 5)],
        [Fraction(-1, 20), Fraction(0), Fraction(1, 10)],
    ]
    diffs = []
    for c_i, a_i, z_i in zip(c_shared, a_coeffs, zetas):
        x_minus = list(c_i)
        x_plus = [c_i[d] + a_i * v0[d] + z_i[d] for d in range(3)]
        diff_i = [x_plus[d] - x_minus[d] for d in range(3)]
        assert diff_i == [a_i * v0[d] + z_i[d] for d in range(3)]
        diffs.append(diff_i)

    # 2. Exact lem:geometry orthogonal/parallel sample decomposition eq:sample-decomposition:
    #    mu_hat = (1/n)*sum (x_i^+ - x_i^-) = U_n * v_0 + eps_perp, where U_n = <mu_hat, v_0>, <eps_perp, v_0> = 0!
    n = len(diffs)
    mu_hat = [sum(diffs[i][d] for i in range(n)) / n for d in range(3)]
    U_n = dot(mu_hat, v0)
    eps_perp = [mu_hat[d] - U_n * v0[d] for d in range(3)]
    assert dot(eps_perp, v0) == 0  # Exact orthogonality!
    Q_n = dot(eps_perp, eps_perp)
    assert Q_n >= 0
    # Pythagorean decomposition: ||mu_hat||^2 == U_n^2 + Q_n!
    assert dot(mu_hat, mu_hat) == U_n ** 2 + Q_n

    # 3. Exact alignment cosine squared eq:recovery-cosine:
    #    pi_hat^2 = U_n^2 / (U_n^2 + Q_n) in [0, 1], with misalignment residual 1 - pi_hat^2 = Q_n / (U_n^2 + Q_n)!
    pi_hat_sq = (U_n ** 2) / (U_n ** 2 + Q_n)
    misalign_sq = Q_n / (U_n ** 2 + Q_n)
    assert pi_hat_sq + misalign_sq == 1
    assert 0 <= pi_hat_sq <= 1

    cert = {
        "arxiv": "2612.10211",
        "U_n": str(U_n),
        "Q_n": str(Q_n),
        "pi_hat_sq": str(pi_hat_sq),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
