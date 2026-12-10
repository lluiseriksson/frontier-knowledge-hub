"""Exact-Q verifier for arXiv:2612.09862 (CHASE conformal KG search)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import comb


def check_exact_dp_and_threshold_nestedness() -> dict:
    edges = [
        (0, 1, Fraction(2, 5)),
        (0, 2, Fraction(3, 4)),
        (1, 3, Fraction(1, 2)),
        (1, 4, Fraction(4, 5)),
        (2, 4, Fraction(1, 5)),
        (3, 5, Fraction(3, 10)),
        (4, 5, Fraction(1, 2)),
        (4, 6, Fraction(1, 4)),
    ]
    INF = Fraction(10**9)
    n_nodes = 7
    b = [INF] * n_nodes
    b[0] = Fraction(0)
    H = 3
    for _ in range(H):
        nxt = list(b)
        for u, v, w in edges:
            if b[u] < INF and b[u] + w < nxt[v]:
                nxt[v] = b[u] + w
        b = nxt

    sigma_5 = b[5]
    sigma_6 = b[6]
    sigma_star = min(sigma_5, sigma_6)
    assert sigma_5 == Fraction(6, 5)
    assert sigma_6 == Fraction(6, 5)
    assert sigma_star == Fraction(6, 5)

    taus = [Fraction(4, 5), Fraction(6, 5), Fraction(3, 2)]
    returned = []
    for tau in taus:
        R_tau = {v for v in range(n_nodes) if b[v] <= tau}
        found = len(R_tau.intersection({5, 6})) > 0
        assert found == (sigma_star <= tau)
        returned.append(sorted(R_tau))
    assert set(returned[0]).issubset(set(returned[1]))
    assert set(returned[1]).issubset(set(returned[2]))
    return {
        "sigma_star": str(sigma_star),
        "R_sets": returned,
    }


def check_split_conformal_bounds_and_binomial_tail() -> dict:
    # Feasible target: k = 3, n = 10 -> alpha = 3/11, 1 - alpha = 8/11 <= rho_H = 4/5
    n = 10
    k = 3
    alpha = Fraction(k, n + 1)
    rho_H = Fraction(4, 5)
    prob_N = sum(
        comb(n, j) * (rho_H ** j) * ((1 - rho_H) ** (n - j))
        for j in range(k)
    )
    lower = 1 - alpha - prob_N
    upper = min(rho_H, 1 - alpha + Fraction(1, n + 1))
    assert alpha == Fraction(3, 11)
    assert prob_N == Fraction(761, 9765625)
    assert upper == Fraction(4, 5)
    assert lower < upper
    return {
        "alpha": str(alpha),
        "P_N_exact": str(prob_N),
        "lower_bound": str(lower),
        "upper_bound": str(upper),
    }


def check_retrieve_filter_ceiling_dominance() -> dict:
    univ = {1, 2, 3, 4, 5}
    A_set = {2, 4}
    queries = [
        ({1, 2}, Fraction(1, 4)),
        ({3, 5}, Fraction(1, 4)),
        ({2, 3, 4}, Fraction(1, 4)),
        ({1, 4}, Fraction(1, 4)),
    ]
    r_C = Fraction(0)
    rho_H = Fraction(0)
    for C_q, w in queries:
        Y_q = univ
        if C_q & A_set:
            r_C += w
        if Y_q & A_set:
            rho_H += w
        assert C_q.issubset(Y_q)
    assert r_C == Fraction(3, 4) <= rho_H == Fraction(1, 1)
    return {"r_C": str(r_C), "rho_H": str(rho_H)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09862",
        "check_1_dp_nestedness": check_exact_dp_and_threshold_nestedness(),
        "check_2_conformal_bounds": check_split_conformal_bounds_and_binomial_tail(),
        "check_3_retrieve_filter": check_retrieve_filter_ceiling_dominance(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
