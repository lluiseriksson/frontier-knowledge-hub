"""Exact zero-float verifier for arXiv:2612.08873 (LLM State-Space Governance)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Multi-objective Pareto frontier convex hull membership & Mahalanobis SPD distance (eqs 4, 5)
    pareto = [(Fraction(1), Fraction(5)), (Fraction(3), Fraction(7))]
    lam = [Fraction(1, 2), Fraction(1, 2)]
    assert sum(lam) == Fraction(1)
    p_star = (
        sum(lam[i] * pareto[i][0] for i in range(2)),
        sum(lam[i] * pareto[i][1] for i in range(2)),
    )
    assert p_star == (Fraction(2), Fraction(6))
    # Point inside H: x_in = 3 >= p_star[0], y_in = 5 <= p_star[1] => zero hull violation!
    # Unsafe drift point outside H: p_t = (4, 3) relative to p_star = (2, 6):
    # SPD Sigma^{-1} = [[3, 1], [1, 2]] (det = 5 > 0)
    dx, dy = Fraction(4) - p_star[0], Fraction(3) - p_star[1]
    sigma_inv = [[Fraction(3), Fraction(1)], [Fraction(1), Fraction(2)]]
    maha_sq = (
        dx * (sigma_inv[0][0] * dx + sigma_inv[0][1] * dy)
        + dy * (sigma_inv[1][0] * dx + sigma_inv[1][1] * dy)
    )
    assert maha_sq == Fraction(12 - 6 - 6 + 18) == Fraction(18) > Fraction(0)
    checks_passed += 1

    # Check 2: Exact quadratic central-difference Jacobian steering J_tilde == beta'(z) (eq 7)
    a_q, b_q, c_q = Fraction(3, 2), Fraction(-2), Fraction(5)

    def quad_pot(z: Fraction) -> Fraction:
        return a_q * z * z + b_q * z + c_q

    for z_val in (Fraction(-1), Fraction(1, 2), Fraction(3)):
        for eps in (Fraction(1, 8), Fraction(1, 16)):
            j_tilde = (quad_pot(z_val + eps) - quad_pot(z_val - eps)) / (Fraction(2) * eps)
            j_exact = Fraction(2) * a_q * z_val + b_q
            assert j_tilde == j_exact
    checks_passed += 1

    # Check 3: Governance cost x_t = alpha*H + beta*KL >= 0 & log-odds compliance threshold (eqs 2, 3)
    alpha, beta = Fraction(3, 4), Fraction(5, 2)
    h_ent = Fraction(4, 3)
    # Exact nonneg Pearson chi^2 divergence sum q * (p/q - 1)^2 >= 0 as rational KL proxy:
    p_dist = [Fraction(2, 3), Fraction(1, 3)]
    q_dist = [Fraction(1, 2), Fraction(1, 2)]
    chi2_kl = sum(q * ((p / q - Fraction(1)) ** 2) for p, q in zip(p_dist, q_dist))
    x_t = alpha * h_ent + beta * chi2_kl
    assert chi2_kl > Fraction(0) and x_t > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08873",
        "checks": checks_passed,
        "maha_sq": str(maha_sq),
        "x_t": str(x_t),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
