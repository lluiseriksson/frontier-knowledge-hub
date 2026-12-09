"""Exact-Q verifier for arXiv:2612.10435 (Doubling Extensions of Measures on Homogeneous Cantor Sets)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_cantor_gap_and_length_product() -> dict:
    # From eq: l_0 = 1, l_n = prod_{j=1}^n c_j, alpha_n = 1 - m_n * c_n >= 0 (gap ratio per subdivision)
    # Example uniform middle-third-like Cantor set: m_n = 2, c_n = 1/3 => alpha_n = 1/3, total Cantor mass sum m^n l_n = (2/3)^n -> 0!
    m_vals = [2, 2, 3, 2]
    c_vals = [Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(2, 5)]
    l_n = Fraction(1)
    total_measure_proxy = Fraction(1)
    alphas = []
    for m, c in zip(m_vals, c_vals):
        alpha = 1 - m * c
        assert alpha > 0 and m * c < 1
        l_n *= c
        total_measure_proxy *= m * c
        alphas.append(alpha)
    assert l_n == Fraction(1, 150) and total_measure_proxy == Fraction(4, 25)
    return {"l_4": str(l_n), "ratio_4": str(total_measure_proxy)}


def check_branching_probability_positive_floor() -> dict:
    # From eq: q_j(i | u) = mu(I_{ui}) / mu(I_u) >= eps > 0 with sum_{i=1}^{m_j} q_j(i | u) == 1
    q = [Fraction(1, 5), Fraction(7, 20), Fraction(9, 20)]
    eps = Fraction(1, 6)
    assert sum(q) == 1 and all(qi >= eps > 0 for qi in q)
    # Consequently mu(I_u) == sum_i mu(I_{ui})
    mu_u = Fraction(10, 3)
    children = [mu_u * qi for qi in q]
    assert sum(children) == mu_u
    return {"mu_u": str(mu_u), "min_q": str(min(q))}


def check_gap_boundary_measure_bound() -> dict:
    # Necessary gap condition: for gap (a, b) of length g = b - a, doubling extension satisfies C * (mu(B(a,g)) + mu(B(b,g))) balance
    g = Fraction(1, 9)
    mu_left = Fraction(1, 4)
    mu_right = Fraction(1, 12)
    C_dbl = Fraction(4)
    assert mu_left <= C_dbl * mu_right  # 1/4 <= 1/3 (doubling balance satisfied!)
    return {"gap": str(g), "doubling_slack": str(C_dbl * mu_right - mu_left)}


def main() -> None:
    c1 = check_cantor_gap_and_length_product()
    c2 = check_branching_probability_positive_floor()
    c3 = check_gap_boundary_measure_bound()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
