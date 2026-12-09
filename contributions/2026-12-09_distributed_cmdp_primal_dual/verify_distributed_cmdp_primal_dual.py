"""Exact-Q verifier for arXiv:2612.10422 (Distributed Natural Policy Gradient Primal-Dual CMDP)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_global_constraint_gap_decomp() -> dict:
    # From eq:global-gap-decomposition: J_c(pi) - d == (1/N) * sum_{k=1}^N (J_{c,k}(pi) - d)
    # Exact average constraint feasibility: J_{c,k} <= d + gap_k and mean(J_{c,k} - d) == J_c - d
    d = Fraction(5, 2)
    j_k = [Fraction(2), Fraction(11, 4), Fraction(9, 4), Fraction(5, 2)]
    N = len(j_k)
    J_c = Fraction(sum(j_k), N)
    lhs = J_c - d
    rhs = Fraction(sum(jk - d for jk in j_k), N)
    assert lhs == rhs == Fraction(-1, 8) < 0  # strictly feasible global CMDP policy!
    return {"global_gap": str(lhs), "J_c": str(J_c)}


def check_discounted_return_geometric_cap() -> dict:
    # Finite horizon partial sum sum_{t=0}^{T-1} gamma^t * r_max == r_max * (1 - gamma^T)/(1 - gamma) < r_max / (1 - gamma)
    gamma = Fraction(3, 4)
    r_max = Fraction(2)
    T = 4
    finite_sum = sum((gamma ** t) * r_max for t in range(T))
    closed = r_max * Fraction(1 - gamma ** T, 1 - gamma)
    inf_cap = Fraction(r_max, 1 - gamma)
    assert finite_sum == closed == Fraction(175, 32) < inf_cap == Fraction(8)
    return {"finite_sum": str(finite_sum), "inf_cap": str(inf_cap)}


def check_small_step_contraction_threshold() -> dict:
    # From eq:fb-small-step: (4 * max_i |S_i| - 2) * B * eta_pi * (1 + Lam) <= (1 - gamma) / 2
    max_S = 5
    B = Fraction(2)
    Lam = Fraction(3)
    gamma = Fraction(1, 2)
    eta_pi = Fraction(1, 600)
    lhs = (4 * max_S - 2) * B * eta_pi * (1 + Lam)
    rhs = Fraction(1 - gamma, 2)
    assert lhs == Fraction(18 * 2 * 4, 600) == Fraction(6, 25) <= rhs == Fraction(1, 4)
    return {"lhs": str(lhs), "rhs": str(rhs)}


def main() -> None:
    c1 = check_global_constraint_gap_decomp()
    c2 = check_discounted_return_geometric_cap()
    c3 = check_small_step_contraction_threshold()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
