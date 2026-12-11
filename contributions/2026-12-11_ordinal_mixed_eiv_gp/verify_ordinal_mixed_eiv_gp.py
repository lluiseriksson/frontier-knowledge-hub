"""Exact zero-float verifier for arXiv:2612.17297 (Ordinal Mixed Inputs EIV-GP)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:threshold-gibbs-main stick-breaking conservation & transformed bounds
    pis = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    t_k = pis[0] + pis[1]
    assert t_k == Fraction(1, 2)
    l_k, h_k, b_k = Fraction(1, 10), Fraction(2, 5), Fraction(0, 1)
    lo_v = (l_k - b_k) / t_k
    hi_v = (h_k - b_k) / t_k
    v_k = (lo_v + hi_v) / 2
    assert lo_v < v_k < hi_v
    assert l_k < b_k + t_k * v_k < h_k
    new_pi_k, new_pi_k1 = t_k * v_k, t_k * (1 - v_k)
    assert new_pi_k + new_pi_k1 == t_k == pis[0] + pis[1]
    assert new_pi_k + new_pi_k1 + pis[2] == 1
    checks_passed += 1

    # Check 2: eq:surface-gp-conditional-app Schur complement covariance contraction & prediction
    # Posterior variance v_* = K(**) - k_{*Z} H^{-1} k_{Z*} strictly below prior variance K(**)
    k_star_star = Fraction(2, 1)
    k_z_star = [Fraction(1, 1), Fraction(1, 2)]
    h_mat = [[Fraction(2, 1), Fraction(1, 2)], [Fraction(1, 2), Fraction(2, 1)]]
    det_h = h_mat[0][0] * h_mat[1][1] - h_mat[0][1] * h_mat[1][0]
    h_inv = [
        [h_mat[1][1] / det_h, -h_mat[0][1] / det_h],
        [-h_mat[1][0] / det_h, h_mat[0][0] / det_h],
    ]
    y_vec = [Fraction(3, 2), Fraction(-1, 2)]
    hinv_y = [sum(h_inv[i][j] * y_vec[j] for j in range(2)) for i in range(2)]
    hinv_k = [sum(h_inv[i][j] * k_z_star[j] for j in range(2)) for i in range(2)]
    mu_post = sum(k_z_star[i] * hinv_y[i] for i in range(2))
    red_var = sum(k_z_star[i] * hinv_k[i] for i in range(2))
    sigma_post = k_star_star - red_var
    assert det_h == Fraction(15, 4) and red_var > 0 and 0 < sigma_post < k_star_star
    checks_passed += 1

    # Check 3: eq:surface-metric-comparison L2/L4 sandwich & Beta(13, 3) correlation mean 13/16
    s_const, d_diam = Fraction(1, 2), Fraction(3, 5)
    norm4_sq = Fraction(1, 4)
    lo_bound = s_const * d_diam * d_diam
    hi_bound = lo_bound + norm4_sq * d_diam
    assert lo_bound == Fraction(9, 50) <= Fraction(1, 4) <= hi_bound == Fraction(33, 100)
    beta_mean = Fraction(13, 13 + 3)
    assert beta_mean == Fraction(13, 16)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17297",
        "new_pis": [str(new_pi_k), str(new_pi_k1)],
        "mu_post": str(mu_post),
        "sigma_post": str(sigma_post),
        "beta_mean": str(beta_mean),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
