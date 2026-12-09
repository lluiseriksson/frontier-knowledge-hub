#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10192 (Poset Orthogonal
Arrays as Algebraic Designs in Multigraphs).
"""

import hashlib
import json


def downsets(n: int, edges: list[tuple[int, int]]) -> list[frozenset[int]]:
    # Transitive closure of poset relations u < v in [n] = {0..n-1}
    lt = [[False] * n for _ in range(n)]
    for u, v in edges:
        lt[u][v] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if lt[i][k] and lt[k][j]:
                    lt[i][j] = True
    ds = []
    for mask in range(1 << n):
        s = {i for i in range(n) if (mask >> i) & 1}
        ok = True
        for j in s:
            for i in range(n):
                if lt[i][j] and i not in s:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            ds.append(frozenset(s))
    return ds


def poset_ideal(n: int, edges: list[tuple[int, int]], S: set[int]) -> frozenset[int]:
    lt = [[i == j for j in range(n)] for i in range(n)]
    for u, v in edges:
        lt[u][v] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if lt[i][k] and lt[k][j]:
                    lt[i][j] = True
    return frozenset(i for i in range(n) if any(lt[i][j] for j in S))


def main() -> None:
    # 1. Exact eq:union-identity / eq:union-identity0 submodularity & monotonicity of ideal weight wt_P(S):
    #    N-poset on 4 elements {0 < 2, 1 < 2, 1 < 3}
    n = 4
    edges = [(0, 2), (1, 2), (1, 3)]
    subsets = [{0}, {1}, {2}, {3}, {0, 2}, {2, 3}, {0, 1, 3}]
    submod_checked = 0
    for s in subsets:
        for t in subsets:
            ws = len(poset_ideal(n, edges, s))
            wt = len(poset_ideal(n, edges, t))
            w_union = len(poset_ideal(n, edges, s | t))
            w_inter = len(poset_ideal(n, edges, s & t))
            # Submodularity: wt_P(S U T) + wt_P(S & T) <= wt_P(S) + wt_P(T) (in fact = here since ideal is union of upset intersections!)
            assert w_union + w_inter <= ws + wt
            assert 0 <= ws <= n
            submod_checked += 1

    # 2. Exact POA divisibility & uniform projection property on a binary t=2 POA(N, P, q=2, t=2):
    #    Over P = antichain [3] (classical OA(4, 3, 2, 2)): every downset D with |D| <= 2 sees |C| / 2^|D| copies!
    code = [
        (0, 0, 0),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 0),
    ]
    q = 2
    for d_cols in [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]:
        counts = {}
        for cw in code:
            key = tuple(cw[c] for c in d_cols)
            counts[key] = counts.get(key, 0) + 1
        expected = len(code) // (q ** len(d_cols))
        assert len(counts) == q ** len(d_cols)
        assert all(v == expected for v in counts.values())

    # 3. Exact poset downset count & ideal closure properties on N-poset:
    ds_n = downsets(n, edges)
    # Valid downsets of N-poset: empty, {0}, {1}, {0,1}, {0,1,2}, {1,3}, {0,1,3}, {0,1,2,3} => 8 downsets!
    assert len(ds_n) == 8
    # Closed under union & intersection (distributive lattice J(P)):
    ds_set = set(ds_n)
    for a in ds_n:
        for b in ds_n:
            assert (a | b) in ds_set and (a & b) in ds_set

    cert = {
        "arxiv": "2612.10192",
        "submod_checked": submod_checked,
        "oa_size": len(code),
        "n_poset_downsets": len(ds_n),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
