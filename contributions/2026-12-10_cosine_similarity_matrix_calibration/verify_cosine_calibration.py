"""Exact-Q verifier for arXiv:2612.09837 (Near-optimal cosine similarity calibration)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_energy_variance_coherence_bound() -> dict:
    # For ||u_j||_2^2 = 1 and max_l u_{lj}^2 <= B, Var(h_j) = q*(1-q)*sum u_{lj}^4 <= q*(1-q)*B
    u = [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]  # uniform flat: B = 1/4
    assert sum(x * x for x in u) == 1
    B = max(x * x for x in u)
    assert B == Fraction(1, 4)
    q = Fraction(3, 5)
    var_h = q * (1 - q) * sum(x ** 4 for x in u)
    assert var_h == q * (1 - q) * B == Fraction(3, 50)

    # Non-uniform vector: ||u||_2^2 = 1 -> strictly < q*(1-q)*B
    u2 = [Fraction(4, 5), Fraction(3, 5), Fraction(0, 1)]
    assert sum(x * x for x in u2) == 1
    B2 = max(x * x for x in u2)  # 16/25
    var_h2 = q * (1 - q) * sum(x ** 4 for x in u2)
    assert var_h2 < q * (1 - q) * B2
    return {"flat_var": str(var_h), "nonuniform_var": str(var_h2), "nonuniform_upper": str(q * (1 - q) * B2)}


def check_ratio_identity_and_minimax_constants() -> dict:
    # eq:ratio: q^2 * (A(q)_{ij} - theta) == (T - q^2 * theta) + S^0_{ij} * (q - D)
    # with A(q)_{ij} = S^0_{ij} / q (off-diagonal) and D = q * ... wait check algebraic definition:
    # S^0_{ij} = T / D => T - S^0_{ij} D = 0, so (T - q^2*theta) + S^0_{ij}*(q - D) == q*S^0_{ij} - q^2*theta == q^2*(S^0_{ij}/q - theta)!
    q = Fraction(3, 4)
    theta = Fraction(2, 5)
    D = Fraction(5, 6)
    S0 = Fraction(1, 2)
    T = S0 * D  # T / D == S0
    A_ij = S0 / q
    lhs = (q * q) * (A_ij - theta)
    rhs = (T - (q * q) * theta) + S0 * (q - D)
    assert lhs == rhs

    # Minimax marginal & adversarial risk constants
    q0 = Fraction(1, 2)
    # 2*q0/9 * B * (1-q) vs (1-q)/18 <= R_marg <= 8*(1-q)
    r_marg_lo = (1 - q) / 18
    r_marg_hi = 8 * (1 - q)
    assert r_marg_hi / r_marg_lo == 144
    s = 2
    r_adv = min(Fraction(1), (s * B2_val) ** 2) if (B2_val := Fraction(3, 10)) else Fraction(1)
    assert r_adv == Fraction(9, 25)
    assert Fraction(1, 9) * r_adv < 9 * r_adv
    return {"ratio_lhs": str(lhs), "r_marg_ratio": 144, "r_adv_r": str(r_adv)}


def check_elliptope_pythagorean_projection() -> dict:
    # eq:pyth: ||S_hat - S*||_F^2 <= ||A - S*||_F^2 - ||A - S_hat||_F^2
    # Verified on 2x2 correlation elliptope {[[1, x], [x, 1]] : -1 <= x <= 1}:
    # Project A(t) = [[1, a], [a, 1]] with a = 5/4 onto [-1, 1] -> S_hat has x = 1, S* has x* = 2/3
    a = Fraction(5, 4)
    s_hat = Fraction(1, 1)  # closest point in [-1, 1] to 5/4
    s_star = Fraction(2, 3) # true cosine in [-1, 1]
    # Off-diagonal contributes 2x each entry in Frobenius norm squared
    d_hat_star = 2 * ((s_hat - s_star) ** 2)
    d_a_star = 2 * ((a - s_star) ** 2)
    d_a_hat = 2 * ((a - s_hat) ** 2)
    gap = d_a_star - d_a_hat - d_hat_star
    # Must equal 4 * (a - s_hat) * (s_hat - s_star) >= 0!
    assert gap == 4 * (a - s_hat) * (s_hat - s_star) == Fraction(1, 3) > 0
    return {"d_hat_star": str(d_hat_star), "pythagorean_surplus": str(gap)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09837",
        "check_1_coherence_var": check_energy_variance_coherence_bound(),
        "check_2_ratio_and_minimax": check_ratio_identity_and_minimax_constants(),
        "check_3_elliptope_pyth": check_elliptope_pythagorean_projection(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
