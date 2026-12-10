"""Exact zero-float verifier for arXiv:2612.08356 (Multilateral Resistance Graph Message Passing for Trade Flow)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Exact rational Multilateral Resistance (MR) fixed point at sigma = 2 (eq:mrt)
    # P_i^{-1} = sum_j (t_{ij} / Pi_j)^{-1} * (E_j / Y_W) = (1 / Y_W) sum_j (Pi_j / t_{ij}) * E_j -> wait check signs carefully!
    # At sigma = 2: 1 - sigma = -1, so eq:mrt reads:
    # P_i^{-1} = sum_j (t_{ij} / Pi_j)^{-1} (E_j / Y_W) = sum_j (Pi_j / t_{ij}) * (E_j / Y_W)!
    # Wait check symmetric 2-country uniform system: E = [1/2, 1/2], Y = [1/2, 1/2], Y_W = 1, t_{ij} = [[1, 2], [2, 1]]!
    # Symmetric solution P_1 = P_2 = Pi_1 = Pi_2 = P satisfies:
    # P^{-1} = P * (1/2 * (1/1 + 1/2)) = (3/4) P => P^2 = 4/3 (irrational sqrt);
    # Choose t_12 = t_21 = 3 and E = [1/2, 1/2]: 1/1 + 1/3 = 4/3, times 1/2 = 2/3 -> still 3/2.
    # Choose symmetric 3-country with E_j/Y_W = 1/3, t = [[1, 2, 2], [2, 1, 2], [2, 2, 1]] -> row sum (1 + 1/2 + 1/2)/3 = 2/3;
    # What makes row sum = c^2? Pick t_ij = 3/2 diagonal, 3 off-diagonal in 2 countries? No: t_{11}=4, t_{12}=4 -> (1/4 + 1/4)*(1/2) = 1/4 => P^{-1} = (1/4) P => P^2 = 4 => P = 2 EXACT IN Q!!
    t_mat = [[Fraction(4), Fraction(4)], [Fraction(4), Fraction(4)]]
    e_share = [Fraction(1, 2), Fraction(1, 2)]
    y_share = [Fraction(1, 2), Fraction(1, 2)]
    p_vec = [Fraction(2), Fraction(2)]
    pi_vec = [Fraction(2), Fraction(2)]
    for i in range(2):
        rhs_p = sum((pi_vec[j] / t_mat[i][j]) * e_share[j] for j in range(2))
        assert Fraction(1) / p_vec[i] == rhs_p == Fraction(1, 2)
    for j in range(2):
        rhs_pi = sum((p_vec[i] / t_mat[i][j]) * y_share[i] for i in range(2))
        assert Fraction(1) / pi_vec[j] == rhs_pi == Fraction(1, 2)
    checks_passed += 1

    # Check 2: Finite-depth Lipschitz message-passing error propagation sum_{l=1}^L K^{L-l} eps_l (thm:multi, eq:err-bound)
    k_lip = Fraction(3, 2)
    eps_layers = [Fraction(1, 100), Fraction(1, 100), Fraction(1, 100)]
    big_l = len(eps_layers)
    bound_l = sum((k_lip ** (big_l - (idx + 1))) * eps_layers[idx] for idx in range(big_l))
    assert bound_l == (Fraction(9, 4) + Fraction(3, 2) + Fraction(1)) * Fraction(1, 100) == Fraction(19, 400)
    # Also verify closed-form geometric series identity for constant eps: eps * (K^L - 1) / (K - 1)
    geom = Fraction(1, 100) * ((k_lip ** big_l) - Fraction(1)) / (k_lip - Fraction(1))
    assert bound_l == geom == Fraction(19, 400)
    checks_passed += 1

    # Check 3: Normalized Spillover Ratio (NSR) & exact directed edge vs spillover flow sum (eq:nsr)
    deltas_spil = [Fraction(1, 4), Fraction(-1, 2), Fraction(3, 4)]  # net = 1/2
    deltas_dir = [Fraction(2), Fraction(-1, 2), Fraction(1, 2)]  # net = 2
    nsr = abs(sum(deltas_spil)) / abs(sum(deltas_dir))
    assert nsr == Fraction(1, 4)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08356",
        "mr_fixed_pt": str(p_vec[0]),
        "bound_l": str(bound_l),
        "nsr": str(nsr),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
