"""Exact rational verifier for spectral resolvent derivative identities, log-substitution ODE, Shapley efficiency, and penalized strong-convexity bounds (arXiv:2612.09480)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import permutations


def main() -> None:
    checks = 0

    # Check 1: Resolvent derivatives & log-substitution weight ODE
    lam = Fraction(5, 2)
    gamma = Fraction(3, 4)
    c = Fraction(1, 2)
    t = Fraction(2, 3)
    B = Fraction(11, 10)
    den = t * gamma + lam
    deriv_t_num = (1 * den - (t + c) * gamma)
    assert deriv_t_num == lam - c * gamma
    lhs_ode = B * (deriv_t_num / (den ** 2)) * B * (t + c)
    rhs_ode = (B * (lam - c * gamma) / den) * (B * (t + c) / den)
    assert lhs_ode == rhs_ode

    h = Fraction(1, 50)
    f_Exact = Fraction(1) / ((t + h) * gamma + lam)
    approx2 = sum(((-1) ** r) * ((gamma * h) ** r) / (den ** (r + 1)) for r in range(3))
    rem_exact = f_Exact - approx2
    assert rem_exact == -((gamma * h / den) ** 3) * f_Exact
    checks += 1

    # Check 2: Exact Shapley values over n=4 cooperative game v(S)
    n = 4
    a = [Fraction(2), Fraction(3), Fraction(1), Fraction(4)]
    w = {(0, 1): Fraction(2), (1, 2): Fraction(-1), (2, 3): Fraction(3), (0, 3): Fraction(1, 2)}

    def val(S: frozenset[int]) -> Fraction:
        return sum(a[i] for i in S) + sum(wt for (i, j), wt in w.items() if i in S and j in S)

    phi = [Fraction(0)] * n
    count = 0
    for perm in permutations(range(n)):
        count += 1
        cur: set[int] = set()
        for player in perm:
            prev_v = val(frozenset(cur))
            cur.add(player)
            phi[player] += val(frozenset(cur)) - prev_v
    phi = [x / count for x in phi]
    assert sum(phi) == val(frozenset(range(n))) - val(frozenset())
    for i in range(n):
        expected = a[i] + Fraction(1, 2) * sum(wt for (u, v), wt in w.items() if u == i or v == i)
        assert phi[i] == expected
    checks += 1

    # Check 3: Strong convexity risk-minimization inequality
    theta0 = [Fraction(1), Fraction(-1), Fraction(2)]
    H_diag = [Fraction(2), Fraction(1), Fraction(3)]
    g0 = [Fraction(-3), Fraction(2), Fraction(1)]
    g_at_0 = [H_diag[k] * theta0[k] + g0[k] for k in range(3)]
    diff = [-g_at_0[k] / (H_diag[k] + lam) for k in range(3)]
    norm2_diff = sum(d * d for d in diff)
    norm2_g0 = sum(x * x for x in g_at_0)
    lhs_sc = (lam ** 2) * norm2_diff
    mid_sc = lam * (-sum(g_at_0[k] * diff[k] for k in range(3)))
    assert lhs_sc <= mid_sc <= norm2_g0
    checks += 1

    payload = {
        "lhs_ode": str(lhs_ode),
        "phi_0": str(phi[0]),
        "norm2_diff": str(norm2_diff),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
