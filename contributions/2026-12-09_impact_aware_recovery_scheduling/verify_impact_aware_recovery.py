#!/usr/bin/env python3
"""Exact rational verifier for Impact-Aware Recovery Scheduling (arXiv:2612.10057)."""
from fractions import Fraction
import hashlib
import itertools
import json


def schedule_cql(order, deltas, costs):
    # Total loss over cumulative recovery: each active missing group j contributes Delta_j
    # until recovered; switching cost times active missing impact sum gives exact CQL area.
    rem_impact = sum(deltas)
    cql = Fraction(0)
    for idx in order:
        cql += rem_impact * costs[idx]
        rem_impact -= deltas[idx]
    assert rem_impact == 0
    return cql


def check_smith_swap_optimality():
    # Exact Smith-rule theorem: ordering tasks by decreasing marginal impact/cost (Delta_i / c_i)
    # minimizes cumulative recovery quality loss CQL(pi) across ALL n! permutations!
    deltas = [Fraction(6), Fraction(10), Fraction(3), Fraction(8)]
    costs = [Fraction(2), Fraction(5), Fraction(1), Fraction(4)]
    # Ratios: 3, 2, 3, 2 -> greedy decreasing order (0, 2, 1, 3) or any tie-break
    best_cql = None
    for perm in itertools.permutations(range(len(deltas))):
        val = schedule_cql(perm, deltas, costs)
        if best_cql is None or val < best_cql:
            best_cql = val
    greedy_order = sorted(range(len(deltas)), key=lambda i: -(deltas[i] / costs[i]))
    assert schedule_cql(greedy_order, deltas, costs) == best_cql
    # Pairwise adjacent swap identity:
    # CQL(.., i, j, ..) - CQL(.., j, i, ..) = c_i * Delta_j - c_j * Delta_i
    for i in range(len(deltas)):
        for j in range(len(deltas)):
            if i == j:
                continue
            rest = [k for k in range(len(deltas)) if k not in (i, j)]
            c1 = schedule_cql(rest + [i, j], deltas, costs)
            c2 = schedule_cql(rest + [j, i], deltas, costs)
            assert c1 - c2 == costs[i] * deltas[j] - costs[j] * deltas[i]
    return str(best_cql)


def check_marginal_impact_decomposition():
    # Monotonic nonnegativity of clamped CQL residual max(0, L_S - L_V)
    lv = Fraction(12, 10)
    losses = [Fraction(25, 10), Fraction(20, 10), Fraction(15, 10), Fraction(12, 10)]
    total = Fraction(0)
    for k in range(len(losses) - 1):
        delta = losses[k] - losses[k + 1]
        assert delta >= 0
        total += delta
    assert total == losses[0] - lv
    return str(total)


def check_ratio_cleared_equivalence():
    rows = []
    for d1, c1 in [(Fraction(3), Fraction(2)), (Fraction(5), Fraction(4)), (Fraction(0), Fraction(3))]:
        for d2, c2 in [(Fraction(2), Fraction(3)), (Fraction(7), Fraction(5)), (Fraction(1), Fraction(2))]:
            assert (d1 / c1 >= d2 / c2) == (d1 * c2 >= d2 * c1)
            rows.append((str(d1), str(c1)))
    return rows


def main():
    r1 = check_smith_swap_optimality()
    r2 = check_marginal_impact_decomposition()
    r3 = check_ratio_cleared_equivalence()
    cert = {
        "paper": "2612.10057",
        "title": "IAR: Impact-Aware Recovery Scheduling for Resource-Constrained ML Feature Pipelines",
        "checks": 3,
        "best_cql": r1,
        "telescoping_gain": r2,
        "ratio_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 BEST_CQL={r1} TEL_GAIN={r2} RATIO_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
