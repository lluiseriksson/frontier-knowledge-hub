#!/usr/bin/env python3
"""Exact rational verifier for Policy-Guided Model Predictive Control (arXiv:2612.10043)."""
from fractions import Fraction
import hashlib
import json


def shifted_mpc_cost_identity(stage_costs, gamma: Fraction, v_f_n: Fraction, l_term: Fraction, v_f_np1: Fraction):
    # V_N = sum_{k=0}^{N-1} gamma^k l_k + gamma^N V_f(x_N)
    # V_N_shifted = sum_{k=1}^{N-1} gamma^{k-1} l_k + gamma^{N-1} l_term + gamma^N V_f(x_{N+1})
    # Notice gamma * V_N_shifted = V_N - l_0 + gamma^N * (l_term + gamma * V_f(x_{N+1}) - V_f(x_N))!
    N = len(stage_costs)
    v_n = sum((gamma ** k) * stage_costs[k] for k in range(N)) + (gamma ** N) * v_f_n
    v_shift = (
        sum((gamma ** (k - 1)) * stage_costs[k] for k in range(1, N))
        + (gamma ** (N - 1)) * l_term
        + (gamma ** N) * v_f_np1
    )
    cl_gap = l_term + gamma * v_f_np1 - v_f_n
    assert gamma * v_shift == v_n - stage_costs[0] + (gamma ** N) * cl_gap
    return v_n, v_shift, cl_gap


def check_shifted_cost_and_decrease():
    gamma = Fraction(9, 10)
    rows = []
    for N in [2, 3, 4]:
        costs = [Fraction(N - k + 1, 2) for k in range(N)]
        # Policy pi stage cost & CLF terminal condition: l_term + gamma*V_f(x_{N+1}) <= V_f(x_N)
        v_f_n = Fraction(4)
        l_term = Fraction(1, 2)
        v_f_np1 = Fraction(3)  # l_term + 0.9 * 3 = 3.2 <= 4 = v_f_n
        v_n, v_shift, cl_gap = shifted_mpc_cost_identity(costs, gamma, v_f_n, l_term, v_f_np1)
        assert cl_gap <= 0
        assert gamma * v_shift <= v_n - costs[0]
        # Undiscounted case gamma = 1 check:
        v_n1, v_s1, g1 = shifted_mpc_cost_identity(costs, Fraction(1), v_f_n, l_term, v_f_np1)
        assert g1 == l_term + v_f_np1 - v_f_n <= 0
        assert v_s1 <= v_n1 - costs[0]
        rows.append((N, str(v_n), str(cl_gap)))
    return rows


def check_bellman_fixed_point_and_terminal_bound():
    # Policy J_pi(x) = l(x, pi(x)) + gamma * J_pi(x^+) for linear contractive chain x^+ = (1/2) x
    # With l(x) = |x| >= 0 and equilibrium x_f = 0 (J_pi(0) = 0), J_pi(x) = x / (1 - gamma/2)
    gamma = Fraction(4, 5)
    denom = Fraction(1) - gamma * Fraction(1, 2)
    rows = []
    for x0 in [Fraction(0), Fraction(1), Fraction(3), Fraction(5, 2)]:
        j_x0 = x0 / denom
        x1 = x0 / 2
        j_x1 = x1 / denom
        assert j_x0 == x0 + gamma * j_x1
        # Terminal cost upper-bound V_f(x, 0) = 2 * J_pi(x) >= J_pi(x) - J_pi(0)
        vf = 2 * j_x0
        assert vf >= j_x0 - Fraction(0)
        if x0 == 0:
            assert vf == 0
        rows.append((str(x0), str(j_x0)))
    return rows


def check_discount_monotone_bound():
    costs = [Fraction(2), Fraction(1), Fraction(1, 2), Fraction(1, 4)]
    prev = None
    rows = []
    for gamma in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
        val = sum((gamma ** k) * costs[k] for k in range(len(costs)))
        if prev is not None:
            assert val >= prev
        prev = val
        rows.append((str(gamma), str(val)))
    return rows


def main():
    r1 = check_shifted_cost_and_decrease()
    r2 = check_bellman_fixed_point_and_terminal_bound()
    r3 = check_discount_monotone_bound()
    cert = {
        "paper": "2612.10043",
        "title": "Policy-Guided Model Predictive Control",
        "checks": 3,
        "shift_samples": len(r1),
        "bellman_samples": len(r2),
        "discount_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 SHIFT_OK={len(r1)} BELLMAN_OK={len(r2)} DISC_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
