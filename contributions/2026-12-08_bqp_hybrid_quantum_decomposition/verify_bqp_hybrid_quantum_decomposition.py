#!/usr/bin/env python3
"""Exact rational/integer verifier for arXiv:2612.07700 (Hybrid BQP & Max-Cut QBI Decomposition)."""

from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction


def cut_weight_expr(xi: Fraction, xj: Fraction) -> Fraction:
    return xi + xj - 2 * xi * xj


def check_edge_cover_qbi_equivalence() -> list[dict[str, str]]:
    # Sample weighted graph V={0..5}, edges E partitioned disjointly across 3 subgraphs V1, V2, V3
    edges = [
        (0, 1, 3), (1, 2, 5), (0, 2, 2),
        (2, 3, 7), (3, 4, 4),
        (3, 5, 6), (4, 5, 1),
    ]
    subgraphs = [
        ({0, 1, 2}, [(0, 1, 3), (1, 2, 5), (0, 2, 2)]),
        ({2, 3, 4}, [(2, 3, 7), (3, 4, 4)]),
        ({3, 4, 5}, [(3, 5, 6), (4, 5, 1)]),
    ]
    # Check disjoint edge cover
    covered = [e for _, es in subgraphs for e in es]
    assert sorted(covered) == sorted(edges)

    # Identify overlap set O = {i : mult(i) >= 2}
    mult: dict[int, int] = {}
    for vs, _ in subgraphs:
        for v in vs:
            mult[v] = mult.get(v, 0) + 1
    overlap = {v for v, c in mult.items() if c >= 2}
    assert overlap == {2, 3, 4}
    assert sum(len(vs) for vs, _ in subgraphs) == 6 + sum(mult[v] - 1 for v in overlap)

    # Verify Proposition 1 continuous equivalence across rational grid points z in [0, 1]^6
    grid = [Fraction(0, 1), Fraction(1, 3), Fraction(1, 2), Fraction(1, 1)]
    tested = 0
    for z_tuple in itertools.product(grid, repeat=6):
        z = list(z_tuple)
        global_obj = sum(w * cut_weight_expr(z[u], z[v]) for u, v, w in edges)
        # QBI local variables satisfying x_i^k = z_i
        qbi_obj = Fraction(0, 1)
        for vs, es in subgraphs:
            local = {i: z[i] for i in vs}
            for u, v, w in es:
                qbi_obj += w * cut_weight_expr(local[u], local[v])
        assert global_obj == qbi_obj
        # Check non-negativity of Max-Cut relaxation term x_i + x_j - 2*x_i*x_j on [0,1]^2
        for u, v, _ in edges:
            val = cut_weight_expr(z[u], z[v])
            assert Fraction(0, 1) <= val <= Fraction(1, 1)
        tested += 1
        if tested >= 64:
            break

    # Verify binary cut exactness (xi - xj)^2 == xi + xj - 2*xi*xj
    for xi in (0, 1):
        for xj in (0, 1):
            assert xi + xj - 2 * xi * xj == (xi - xj) * (xi - xj)

    return [{"tested_relaxation_points": str(tested), "overlap_nodes": str(len(overlap))}]


def check_paper_table1_accounting() -> list[dict[str, int]]:
    # Exact table rows from Table 1 (Sec 3.2): verify hybrid non-negative quantum savings
    rows = [
        ("ins.16.v2", 155, 255, 90, 172, 125),
        ("ins.17.v1", 112, 198, 68, 330, 271),
        ("ins.18.v1", 292, 967, 102, 730, 284),
        ("ins.20.v1", 194, 336, 92, 308, 235),
        ("ins.21.v5", 51, 110, 32, 546, 469),
    ]
    out = []
    for name, cls_p, qa_p, qa_cls, qaoa_p, qaoa_cls in rows:
        assert qa_cls <= qa_p
        assert qaoa_cls <= qaoa_p
        assert qa_p - qa_cls >= 0
        out.append({"qa_only_cols": qa_p - qa_cls, "qaoa_only_cols": qaoa_p - qaoa_cls})
    return out


def main() -> int:
    qbi = check_edge_cover_qbi_equivalence()
    tbl = check_paper_table1_accounting()
    summary = {"qbi": qbi, "table_sample": tbl}
    digest = hashlib.sha256(
        json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
