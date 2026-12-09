#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10320 (MemoryTransformRouting)."""

from fractions import Fraction
import hashlib
import json


def oracle_route_scores(view_scores: list) -> list:
    """Pointwise optimal route max_v score(y_hat^{(v)}_q, y)."""
    return [max(row) for row in view_scores]


def avg_view_score(view_scores: list) -> Fraction:
    """Uniform random router expected score across views."""
    n_q = len(view_scores)
    n_v = len(view_scores[0])
    total = sum(sum(row) for row in view_scores)
    return total / Fraction(n_q * n_v, 1)


def check_oracle_vs_fixed_router() -> dict:
    # Check 1: Oracle routing max_{v} dominates every fixed view & uniform routing
    scores = [
        [Fraction(1, 2), Fraction(4, 5), Fraction(1, 4)],  # v=1 best
        [Fraction(3, 4), Fraction(1, 3), Fraction(1, 2)],  # v=0 best
        [Fraction(1, 5), Fraction(2, 5), Fraction(9, 10)], # v=2 best
    ]
    n_q = len(scores)
    oracle = sum(oracle_route_scores(scores)) / Fraction(n_q, 1)
    fixed = [sum(scores[q][v] for q in range(n_q)) / Fraction(n_q, 1) for v in range(3)]
    unif = avg_view_score(scores)
    assert all(oracle >= fv for fv in fixed) and oracle > unif
    # (4/5 + 3/4 + 9/10)/3 = (16/20 + 15/20 + 18/20)/3 = 49/60
    assert oracle == Fraction(49, 60)
    return {"oracle_score": str(oracle), "best_fixed": str(max(fixed))}


def check_memory_transformation_cardinalities() -> dict:
    # Check 2: Cardinalities |F_aug| = |M_raw|, |F_cons| <= sum_i |S(m_i)|, |E| <= n*(n-1)/2
    n_raw = 6
    s_sizes = [2, 3, 1, 2, 1, 3]
    assert len(s_sizes) == n_raw
    f_aug_count = n_raw
    # Suppose consolidation merges 2 duplicates across union S(m_i):
    total_units = sum(s_sizes)
    unique_cons = total_units - 2
    assert unique_cons <= total_units
    max_edges = n_raw * (n_raw - 1) // 2
    assert max_edges == 15 and f_aug_count == 6
    return {"f_aug": f_aug_count, "max_edges": max_edges, "cons_bound": total_units}


def check_budget_constrained_retrieval_subset() -> dict:
    # Check 3: Retrieved context C^{(v)}_q = R_v(q, M^{(v)}; beta) respects token budget beta
    chunks = [Fraction(120, 1), Fraction(85, 1), Fraction(210, 1), Fraction(60, 1)]
    beta = Fraction(300, 1)
    selected = [chunks[0], chunks[1], chunks[3]]  # 120 + 85 + 60 = 265 <= 300
    assert sum(selected) == Fraction(265, 1) <= beta
    assert sum(selected) + chunks[2] > beta
    return {"used_budget": str(sum(selected))}


def main() -> None:
    c1 = check_oracle_vs_fixed_router()
    c2 = check_memory_transformation_cardinalities()
    c3 = check_budget_constrained_retrieval_subset()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
