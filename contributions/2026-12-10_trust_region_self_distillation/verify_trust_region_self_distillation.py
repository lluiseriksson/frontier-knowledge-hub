"""Exact zero-float verifier for arXiv:2612.08430 (Trust-Region Self-Distillation Continual Learning)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Generalized Rayleigh quotient kappa = max (v^T F_old v)/(v^T F_new v) & forgetting bound (eq:mainbound)
    # Diagonal Fisher information matrices F_old = diag(3, 8, 5), F_new = diag(2, 4, 10) -> ratios = [3/2, 2, 1/2] -> kappa = 2
    f_old = [Fraction(3), Fraction(8), Fraction(5)]
    f_new = [Fraction(2), Fraction(4), Fraction(10)]
    kappa = max(fo / fn for fo, fn in zip(f_old, f_new))
    assert kappa == Fraction(2)
    # Update dtheta = [1/5, 1/4, 1/10] -> eps_quad = (1/2) sum F_new_i dtheta_i^2, phi_quad = (1/2) sum F_old_i dtheta_i^2
    dtheta = [Fraction(1, 5), Fraction(1, 4), Fraction(1, 10)]
    eps_quad = Fraction(1, 2) * sum(fn * d * d for fn, d in zip(f_new, dtheta))
    phi_quad = Fraction(1, 2) * sum(fo * d * d for fo, d in zip(f_old, dtheta))
    assert phi_quad <= kappa * eps_quad
    assert eps_quad == Fraction(43, 200) and phi_quad == Fraction(67, 200)
    checks_passed += 1

    # Check 2: f-divergence local chi-square geometry D_f(q || a) = (c_f / 2) * sum (q - a)^2 / a (eq:app-f-local-geometry, thm:app-fdiv-forgetting)
    a_dist = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    q_dist = [Fraction(9, 20), Fraction(3, 10), Fraction(1, 4)]
    assert sum(a_dist) == Fraction(1) and sum(q_dist) == Fraction(1)
    c_f = Fraction(2)  # e.g., chi^2 or scaled Pearson f''(1)=2
    d_f_local = (c_f / 2) * sum(((q - a) ** 2) / a for q, a in zip(q_dist, a_dist))
    assert d_f_local == Fraction(1, 200) + Fraction(1, 100) + 0 == Fraction(3, 200)
    # Normalized bound Phi <= (kappa / c_f) * eps_f
    forgetting_cap = (kappa / c_f) * d_f_local
    assert forgetting_cap == Fraction(3, 200)
    checks_passed += 1

    # Check 3: Trust-region KL geometric path exponent beta_C & surrogate KL balance (eq:trsd-kl-path, eq:trsd-kl-beta)
    s_kl = Fraction(9, 25)
    c_budget = Fraction(1, 50)
    ratio_sq = (2 * c_budget) / s_kl  # (2/50) / (9/25) = 1/9 -> sqrt = 1/3
    beta_c = Fraction(1, 3)
    assert beta_c * beta_c == ratio_sq < Fraction(1)
    # Verify convex combination of log-ratios matches beta_C interpolation
    log_student = [Fraction(1), Fraction(-2), Fraction(1)]
    log_teacher = [Fraction(4), Fraction(1), Fraction(-5)]
    interp = [(Fraction(1) - beta_c) * ls + beta_c * lt for ls, lt in zip(log_student, log_teacher)]
    assert interp == [Fraction(2), Fraction(-1), Fraction(-1)]
    checks_passed += 1

    cert = {
        "arxiv": "2612.08430",
        "kappa": str(kappa),
        "eps_quad": str(eps_quad),
        "phi_quad": str(phi_quad),
        "d_f_local": str(d_f_local),
        "beta_c": str(beta_c),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
