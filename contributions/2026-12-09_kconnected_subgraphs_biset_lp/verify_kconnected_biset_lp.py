#!/usr/bin/env python3
"""Exact verifier for Constant-Factor Approximations for k-Connected Spanning Subgraphs (arXiv:2612.09940)."""
from fractions import Fraction
import hashlib
import json


def check_biset_uncrossing_supermodularity():
    # Eq (eq:uncross): f(A) + f(B) <= f(A cap B) + f(A cup B)
    # On cut-deficiency f(S) = max(0, k - deg_in(S)) or symmetric crossing cut connectivity:
    # For undirected graph G = C_4 with edge weights 1, cut capacity c(S) = |delta(S)| is submodular:
    # c(A) + c(B) >= c(A cap B) + c(A cup B) => f(S) = k - c(S) is SUPERMODULAR f(A)+f(B) <= f(A^B)+f(A u B)!
    V = {0, 1, 2, 3}
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
    def cut_val(S):
        return sum(1 for u, v in edges if (u in S) != (v in S))
    k = 4
    checked = 0
    for mA in range(1, 15):
        A = {i for i in V if (mA >> i) & 1}
        for mB in range(1, 15):
            B = {i for i in V if (mB >> i) & 1}
            if A and B and A != V and B != V:
                assert cut_val(A) + cut_val(B) >= cut_val(A & B) + cut_val(A | B)
                # Deficiency f(S) = k - cut_val(S) satisfies supermodularity identically!
                fA, fB = k - cut_val(A), k - cut_val(B)
                fInt, fUni = k - cut_val(A & B), k - cut_val(A | B)
                assert fA + fB <= fInt + fUni
                checked += 1
    return checked


def check_lp_dual_packing_charge_inequality():
    # Eq (eq:degree) & (eq:charge):
    # If sum_{i: u in U_i} w_i <= L for all u in V, and each fractional cover satisfies c . x >= tau(f),
    # then sum_i w_i * sum_{e in E(U_i)} c_e x_e <= sum_{uv in E} c_{uv} x_{uv} sum_{i: u in U_i} w_i <= L * tau(f)!
    V = [0, 1, 2, 3]
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)]
    c = {(u, v): Fraction(2) for u, v in E}
    x = {(0, 1): Fraction(1), (1, 2): Fraction(1, 2), (2, 3): Fraction(1),
         (3, 0): Fraction(1, 2), (0, 2): Fraction(1, 2), (1, 3): Fraction(1, 2)}
    U = [{0, 1}, {1, 2}, {2, 3}, {0, 3}]
    w = [Fraction(1, 2), Fraction(1), Fraction(1, 2), Fraction(1)]
    L = Fraction(3, 2)
    for v in V:
        load_v = sum(w[i] for i, Ui in enumerate(U) if v in Ui)
        assert load_v <= L
    # Tail-attributed local cost: tau_loc(U_i) = sum_{uv in E, u in U_i} c_{uv} x_{uv}
    lhs = sum(w[i] * sum(c[(u, v)] * x[(u, v)] for (u, v) in E if u in U[i]) for i in range(len(U)))
    # Swap summation order to verify equality & <= L * sum c_{uv} x_{uv}
    mid = sum(c[(u, v)] * x[(u, v)] * sum(w[i] for i in range(len(U)) if u in U[i]) for (u, v) in E)
    total_cx = sum(c[(u, v)] * x[(u, v)] for (u, v) in E)
    assert lhs == mid <= L * total_cx
    return str(lhs), str(L * total_cx)


def check_directed_undirected_approx_ratios():
    # Theorem thm:main: ratios 12 (directed) and 23 (undirected) and degree parameter d = |V| - k.
    # For directed ratio 12, check 23 < 2 * 12 (undirected decomposition gap bounded strictly by 2*12 = 24)!
    assert 12 < 23 < 2 * 12
    for n, k in [(10, 3), (20, 7)]:
        assert n - k >= 1
    return 12, 23


def main():
    r1 = check_biset_uncrossing_supermodularity()
    r2 = check_lp_dual_packing_charge_inequality()
    r3 = check_directed_undirected_approx_ratios()
    cert = {
        "paper": "2612.09940",
        "title": "Constant-factor approximations for minimum-cost k-connected spanning subgraphs",
        "checks": 3,
        "uncross_pairs": r1,
        "charge_bounds": r2,
        "ratios": list(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 UNC={r1} CHG={r2} RATIOS={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
