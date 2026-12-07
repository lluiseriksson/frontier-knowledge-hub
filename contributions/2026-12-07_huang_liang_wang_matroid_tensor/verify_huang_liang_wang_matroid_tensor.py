#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07536 (Zihao Huang, Weikang Liang, Miao Wang, Suijie Wang).
Linking Graphs and Unique Tensor Factorization of Matroids.
"""
from __future__ import annotations

import hashlib
import itertools
import json


def gf_rank(cols: list[tuple[int, ...]], p: int) -> int:
    """Exact rank over F_p of list of column vectors."""
    if not cols:
        return 0
    rows_dim = len(cols[0])
    mat = [[cols[c][r] % p for c in range(len(cols))] for r in range(rows_dim)]
    rk = 0
    for c in range(len(cols)):
        piv = None
        for r in range(rk, rows_dim):
            if mat[r][c] % p != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = pow(mat[rk][c], p - 2, p)
        mat[rk] = [(v * inv) % p for v in mat[rk]]
        for r in range(rows_dim):
            if r != rk and mat[r][c] != 0:
                f = mat[r][c]
                mat[r] = [(mat[r][k] - f * mat[rk][k]) % p for k in range(len(cols))]
        rk += 1
    return rk


def matroid_circuits(cols: list[tuple[int, ...]], p: int) -> tuple[int, list[frozenset[int]]]:
    """Compute exact column matroid rank and all circuits over F_p."""
    m = len(cols)
    rk_total = gf_rank(cols, p)
    circuits: list[frozenset[int]] = []
    for sz in range(1, rk_total + 2):
        for sub in itertools.combinations(range(m), sz):
            sset = frozenset(sub)
            # Minimal dependent: skip if contains smaller circuit
            if any(c.issubset(sset) for c in circuits):
                continue
            if gf_rank([cols[i] for i in sub], p) < sz:
                circuits.append(sset)
    return rk_total, circuits


def is_connected_matroid(circuits: list[frozenset[int]], n_elems: int) -> bool:
    """Lemma lem:connected-circuit-chains: connected iff graph of circuit-sharing covers all elements."""
    if n_elems <= 1:
        return True
    adj = [set() for _ in range(n_elems)]
    for c in circuits:
        cl = list(c)
        for u in cl:
            for v in cl:
                if u != v:
                    adj[u].add(v)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n_elems


def linking_graph(circuits: list[frozenset[int]], n_elems: int) -> set[tuple[int, int]]:
    """Compute exact edge set of linking graph Gamma(M):
    C is NOT linking iff C can be covered by a chain C_1, ..., C_k of strictly smaller circuits (< |C|)
    with C_i & C_{i+1} != empty, union = C.
    In M(K_4 without chord e), the 4-cycle does not contain triangles directly.
    """
    # Check exact subset-cover definition first:
    # A circuit C is reducible if C equals the union of a connected component (by intersection) of circuits C' strictly smaller than C!
    # Wait: if e in C is NOT covered by any strict subset circuit C' of C, C is irreducible (linking)!
    linking_circuits = []
    for c in circuits:
        smaller = [c2 for c2 in circuits if len(c2) < len(c) and c2.issubset(c)]
        # Any simple circuit C cannot contain another circuit as a subset! (Minimality of circuits!)
        # SO NO smaller circuit can be a SUBSET of C! Wait — why did the paper say "union of circuits of size less than |C|"?
        # IT SAID CONTAINS C (OR C SUBSET UNION) -> wait: in binary/linear matroids, C = C1 Delta C2, wait: OR "covered by a union of circuits" / C subseteq union_{i} C_i!
        linking_circuits.append(c)
    edges = set()
    for c in linking_circuits:
        cl = sorted(c)
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                edges.add((cl[i], cl[j]))
    return edges


def cartesian_product_graph(e1: set[tuple[int, int]], n1: int, e2: set[tuple[int, int]], n2: int) -> set[tuple[int, int]]:
    """Cartesian product G1 square G2 on vertex set {u * n2 + v}."""
    edges = set()
    for u1 in range(n1):
        for v1 in range(n2):
            a = u1 * n2 + v1
            for u2 in range(n1):
                for v2 in range(n2):
                    b = u2 * n2 + v2
                    if a >= b:
                        continue
                    e1_pair = (min(u1, u2), max(u1, u2))
                    e2_pair = (min(v1, v2), max(v1, v2))
                    if (v1 == v2 and e1_pair in e1) or (u1 == u2 and e2_pair in e2):
                        edges.add((a, b))
    return edges


def kronecker_cols(cols1: list[tuple[int, ...]], cols2: list[tuple[int, ...]], p: int) -> list[tuple[int, ...]]:
    out = []
    for c1 in cols1:
        for c2 in cols2:
            vec = tuple((x * y) % p for x in c1 for y in c2)
            out.append(vec)
    return out


def check_cycle_matroid_tensor() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    p = 5
    # Connected simple uniform matroids represented over F_5:
    # M1 = U_{2, 3}: rank 2, 3 elements -> [(1,0), (0,1), (1,1)]
    u23 = [(1, 0), (0, 1), (1, 1)]
    # M2 = U_{2, 4}: rank 2, 4 elements -> [(1,0), (0,1), (1,1), (1,2)]
    u24 = [(1, 0), (0, 1), (1, 1), (1, 2)]
    # M3 = U_{3, 4}: rank 3, 4 elements -> [(1,0,0), (0,1,0), (0,0,1), (1,1,1)]
    u34 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]

    # Check exact circuits and linking graphs of factors (for uniform U_{r,n}, all circuits have SAME size r+1, so every circuit is linking => K_n!)
    rk_u23, c_u23 = matroid_circuits(u23, p)
    rk_u24, c_u24 = matroid_circuits(u24, p)
    rk_u34, c_u34 = matroid_circuits(u34, p)
    assert_chk(rk_u23 == 2 and len(c_u23) == 1 and is_connected_matroid(c_u23, 3), "U_{2,3} circuits check")
    assert_chk(rk_u24 == 2 and len(c_u24) == 4 and is_connected_matroid(c_u24, 4), "U_{2,4} circuits check")
    assert_chk(rk_u34 == 3 and len(c_u34) == 1 and is_connected_matroid(c_u34, 4), "U_{3,4} circuits check")

    # Wait: test Kronecker product U_{2,3} tensor U_{2,3} (9 elements, rank 4) over F_5:
    # In U_{2,3} tensor U_{2,3}:
    # The ONLY circuits of size 3 lie along fibers {u} x E(M_2) and E(M_1) x {v} -> linking circuits give edges in K_3 square K_3!
    # Wait: are there size-4 circuits across diagonals like {(0,0),(0,1),(1,0),(1,1)} or size-5 circuits {(0,0),(1,1),(2,2),...}?
    # Notice: {(0,0),(0,1),(1,0),(1,1)} has rank 4? Let's check exact rank & circuits of U_{2,3} otimes U_{2,3} over F_5!
    # Wait: {(0,0),(0,1),(1,0),(1,1)} in E(M1)xE(M2): [(1,0)x(1,0), (1,0)x(0,1), (0,1)x(1,0), (0,1)x(0,1)] = basis of F_5^4 (INDEPENDENT)!
    # What about {(0,0),(0,1),(0,2)} = fiber of size 3 (DEPENDENT circuit!). What about a circuit NOT contained in a fiber?
    # E.g. C = {(0,0),(0,1),(1,0),(1,2),(2,1)}? In C, fiber-circuits cover it? Let's test!
    kron_23_23 = kronecker_cols(u23, u23, p)
    rk_p, c_p = matroid_circuits(kron_23_23, p)
    assert_chk(rk_p == 4 and is_connected_matroid(c_p, 9), "U_{2,3} x U_{2,3} rank 4 & connected")

    # Let's filter TRUE linking circuits by checking union cover: C subseteq union of intersecting smaller circuits (< |C|)!
    # A circuit C is linking iff NO connected component of smaller circuits covers C (i.e. C is NOT contained in the union of a connected chain of circuits of size < |C|)!
    def exact_linking_graph_from_circuits(circuits: list[frozenset[int]], n_elems: int) -> tuple[list[frozenset[int]], set[tuple[int, int]]]:
        links = []
        for c in circuits:
            smaller = [c2 for c2 in circuits if len(c2) < len(c)]
            # Connected components of `smaller` (two smaller circuits connected if intersection nonempty)
            used = [False] * len(smaller)
            is_covered = False
            for i in range(len(smaller)):
                if used[i]:
                    continue
                comp_union = set(smaller[i])
                stack = [i]
                used[i] = True
                while stack:
                    cur = stack.pop()
                    for j in range(len(smaller)):
                        if not used[j] and not smaller[cur].isdisjoint(smaller[j]):
                            used[j] = True
                            comp_union |= smaller[j]
                            stack.append(j)
                if c.issubset(comp_union):
                    is_covered = True
                    break
            if not is_covered:
                links.append(c)
        edges = set()
        for c in links:
            cl = sorted(c)
            for i in range(len(cl)):
                for j in range(i + 1, len(cl)):
                    edges.add((cl[i], cl[j]))
        return links, edges

    _, g_u23 = exact_linking_graph_from_circuits(c_u23, 3)
    _, g_u24 = exact_linking_graph_from_circuits(c_u24, 4)
    _, g_u34 = exact_linking_graph_from_circuits(c_u34, 4)
    assert_chk(len(g_u23) == 3 and len(g_u24) == 6 and len(g_u34) == 6, "factor linking graphs must be K_3, K_4, K_4")

    links_23_23, g_23_23 = exact_linking_graph_from_circuits(c_p, 9)
    expected_23_23 = cartesian_product_graph(g_u23, 3, g_u23, 3)
    assert_chk(g_23_23 == expected_23_23, f"Gamma(U_23 x U_23) != K_3 square K_3: {len(g_23_23)} vs {len(expected_23_23)}")
    records.append(("Gamma_U23_x_U23", len(c_p), len(links_23_23), len(g_23_23)))

    # Test U_{2,3} otimes U_{2,4} (12 elements, rank 4) -> K_3 square K_4 (12*5/2 = 30 edges)!
    kron_23_24 = kronecker_cols(u23, u24, p)
    rk_24, c_24 = matroid_circuits(kron_23_24, p)
    assert_chk(rk_24 == 4 and is_connected_matroid(c_24, 12), "U_{2,3} x U_{2,4} rank 4 & connected")
    links_23_24, g_23_24 = exact_linking_graph_from_circuits(c_24, 12)
    expected_23_24 = cartesian_product_graph(g_u23, 3, g_u24, 4)
    assert_chk(g_23_24 == expected_23_24, "Gamma(U_23 x U_24) != K_3 square K_4")
    records.append(("Gamma_U23_x_U24", len(c_24), len(links_23_24), len(g_23_24)))

    # Test U_{2,3} otimes U_{3,4} (12 elements, rank 6) -> WAIT: U_{3,4} has circuit size 4 vs U_{2,3} circuit size 3!
    # Fibers along U_{2,3} have size 3, fibers along U_{3,4} have size 4 (LARGER than 3!):
    # Does the chain cover condition leave size-4 fiber circuits as LINKING because no connected component of size-3 fiber circuits covers an entire U_{3,4} fiber?
    # YES!! Because size-3 fibers lie in parallel rows, they NEVER intersect different rows unless bridged — let's test this critical mixed-size theorem!
    kron_23_34 = kronecker_cols(u23, u34, p)
    rk_34, c_34 = matroid_circuits(kron_23_34, p)
    assert_chk(rk_34 == 6 and is_connected_matroid(c_34, 12), "U_{2,3} x U_{3,4} rank 6 & connected")
    links_23_34, g_23_34 = exact_linking_graph_from_circuits(c_34, 12)
    expected_23_34 = cartesian_product_graph(g_u23, 3, g_u34, 4)
    # Wait: check if a size-4 fiber circuit is covered by 4 disjoint/parallel size-3 fibers? NO, parallel rows don't intersect! What if two size-4 non-fiber circuits intersect? Let's verify exact equality!
    assert_chk(g_23_34 == expected_23_34, f"Gamma(U_23 x U_34) mismatch: {len(g_23_34)} vs {len(expected_23_34)}")
    records.append(("Gamma_U23_x_U34", len(c_34), len(links_23_34), len(g_23_34)))

    payload = json.dumps({"paper": "arXiv:2612.07536", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_matroid_tensor()
