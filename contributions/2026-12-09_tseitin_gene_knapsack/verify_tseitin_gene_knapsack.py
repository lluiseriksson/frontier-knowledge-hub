#!/usr/bin/env python3
"""Exact-integer verifier for arXiv:2612.10363 (TseitinGeneKnapsack)."""

from fractions import Fraction
import hashlib
import json


def tseitin_and3_cnf(g1: int, g2: int, g3: int, p7: int) -> bool:
    """Exact CNF clauses for p7 <-> (g1 /\\ g2 /\\ g3) over {0,1}^4."""
    c1 = (p7 == 0) or (g1 == 1)
    c2 = (p7 == 0) or (g2 == 1)
    c3 = (p7 == 0) or (g3 == 1)
    c4 = (g1 == 0) or (g2 == 0) or (g3 == 0) or (p7 == 1)
    return c1 and c2 and c3 and c4


def tseitin_and3_ilp(g1: int, g2: int, g3: int, p7: int) -> bool:
    """Exact linear inequalities: g1+g2+g3-p7<=2, p7-g_k<=0 over {0,1}^4."""
    return (
        (g1 + g2 + g3 - p7 <= 2)
        and (p7 - g1 <= 0)
        and (p7 - g2 <= 0)
        and (p7 - g3 <= 0)
    )


def check_tseitin_and3_equivalence() -> dict:
    # Check 1: Exhaustive equivalence across all 16 binary vectors (g1, g2, g3, p7)
    true_models = 0
    for g1 in (0, 1):
        for g2 in (0, 1):
            for g3 in (0, 1):
                for p7 in (0, 1):
                    lhs = (p7 == (g1 & g2 & g3))
                    rhs_cnf = tseitin_and3_cnf(g1, g2, g3, p7)
                    rhs_ilp = tseitin_and3_ilp(g1, g2, g3, p7)
                    assert lhs == rhs_cnf == rhs_ilp
                    if lhs:
                        true_models += 1
    assert true_models == 8
    return {"checked_vectors": 16, "valid_models": true_models}


def check_flux_balance_knockout() -> dict:
    # Check 2: Stoichiometric matrix S * x = 0 with reaction bounds p_i * lb_i <= x_i <= p_i * ub_i
    # Toy network: uptake x0 -> split (x1, x2) -> biomass/target:
    # S = [[1, -1, -1, 0], [0, 1, 0, -1]] on x = [x0, x1, x2, x_bio]
    bounds = [
        (Fraction(0, 1), Fraction(10, 1)),
        (Fraction(0, 1), Fraction(8, 1)),
        (Fraction(0, 1), Fraction(6, 1)),
        (Fraction(0, 1), Fraction(10, 1)),
    ]
    # Knockout gene g2 => p2 = 0 forces x2 = 0, so growth-coupled x_bio = x1 = x0
    p = [1, 1, 0, 1]
    x = [Fraction(6, 1), Fraction(6, 1), Fraction(0, 1), Fraction(6, 1)]
    s_x = [x[0] - x[1] - x[2], x[1] - x[3]]
    assert all(v == Fraction(0, 1) for v in s_x)
    for pi, (lb, ub), xi in zip(p, bounds, x):
        assert pi * lb <= xi <= pi * ub
    assert x[2] == Fraction(0, 1) and x[3] == x[0]
    return {"knockout_x2": str(x[2]), "coupled_bio": str(x[3])}


def check_pruning_max_knockouts() -> dict:
    # Check 3: Equivalent 2-input Tseitin AND CNF <-> ILP across all 8 assignments + max sum(g_k)
    valid = []
    for a in (0, 1):
        for b in (0, 1):
            for tau in (0, 1):
                cnf = ((tau == 0) or (a == 1)) and ((tau == 0) or (b == 1)) and ((a == 0) or (b == 0) or (tau == 1))
                ilp = (a + b - tau <= 1) and (tau - a <= 0) and (tau - b <= 0)
                assert cnf == ilp == (tau == (a & b))
                if cnf and tau == 0:
                    valid.append(a + b)
    assert max(valid) == 1  # Disabling tau requires pruning >= 1 gene; max active g_k = 1
    return {"max_active_on_tau_zero": max(valid)}


def main() -> None:
    c1 = check_tseitin_and3_equivalence()
    c2 = check_flux_balance_knockout()
    c3 = check_pruning_max_knockouts()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
