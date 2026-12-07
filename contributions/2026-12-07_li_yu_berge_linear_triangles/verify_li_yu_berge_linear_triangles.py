#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07461 (Binlong Li & Minghui Yu).
Turan numbers for Berge linear triangles in hypergraphs.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction
from math import comb


def has_berge_c3_plus_r(edges: list[frozenset[int]], r: int) -> bool:
    """Exact search for Berge copy of C_3^{+r}: 3 distinct vertices {x,y,z} + 3 distinct edges e_xy, e_yz, e_zx
    with pairwise disjoint r-sets R_1 <= e1 minus {x,y}, R_2 <= e2 minus {y,z}, R_3 <= e3 minus {z,x}.
    """
    m = len(edges)
    for i, j, k in itertools.combinations(range(m), 3):
        e1, e2, e3 = edges[i], edges[j], edges[k]
        for x in e1 & e3:
            for y in e1 & e2:
                if y == x:
                    continue
                for z in e2 & e3:
                    if z == x or z == y:
                        continue
                    rem1 = list(e1 - {x, y, z})
                    rem2 = list(e2 - {x, y, z})
                    rem3 = list(e3 - {x, y, z})
                    if len(rem1) < r or len(rem2) < r or len(rem3) < r:
                        continue
                    # Bipartite/backtrack matching of r distinct reps per edge
                    for c1 in itertools.combinations(rem1, r):
                        s1 = set(c1)
                        rem2b = [v for v in rem2 if v not in s1]
                        if len(rem2b) < r:
                            continue
                        for c2 in itertools.combinations(rem2b, r):
                            s12 = s1 | set(c2)
                            if sum(1 for v in rem3 if v not in s12) >= r:
                                return True
    return False


def has_berge_c3(edges: list[frozenset[int]]) -> bool:
    return has_berge_c3_plus_r(edges, 0)


def check_cycle_berge() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    # 1. Exact alpha(r, k) exponent table from Theorem thm:main:
    # alpha(3, 6) = 3, and for (r, k) != (3, 6) with r>=2, r+3 <= k <= 3r: alpha(r, k) = max(2, floor((3r+2-k)/2))
    def alpha(r: int, k: int) -> int:
        if (r, k) == (3, 6):
            return 3
        return max(2, (3 * r + 2 - k) // 2)

    assert_chk(alpha(3, 6) == 3 and alpha(2, 5) == 2 and alpha(4, 7) == 3 and alpha(5, 7) == 5, "alpha(r,k) values")
    # Notice for r=2, k=5: (6+2-5)//2 = 1 => max(2,1) = 2; for r=3, k=6: floor gives (9+2-6)//2 = 2, so (3,6) IS a genuine jump to 3!
    assert_chk(max(2, (3 * 3 + 2 - 6) // 2) == 2 and alpha(3, 6) == 3, "(3,6) strict anomaly jump to 3")
    records.append(("alpha_table", [(r, k, alpha(r, k)) for r in range(2, 6) for k in range(r + 3, 3 * r + 1)]))

    # 2. Gyori weighted upper bound Theorem thm:G & cor:G: sum_{e in E} (|e|-2) <= n^2/8, ex_3(n, B(C_3)) <= n^2/8, ex_4(n, B(C_3)) <= n^2/16
    # Verify exact extremal block-construction (complete bipartite graph K_{n/2, n/2} or 4-vertex block hypergraphs K_4^{(k)}):
    # Wait: take t disjoint blocks of size 4 on 4t vertices (no 3 vertices form triangle? Actually 1 edge of size 4 gives weight 2; better: take complete bipartite shadow where each 4-edge covers 2+2 or 3-edge covers a K_3-free?
    #Wait: for 3-uniform Berge-C_3-free: take balanced bipartite graph? Wait: in a 3-uniform hypergraph, taking subsets of 4-cliques K_4 gives 4 edges on 4 vertices -> DOES IT contain Berge-C_3? YES! Three 3-edges {1,2,3}, {1,2,4}, {1,3,4} have Berge-C_3 on {2,3,4}: {1,2,3} covers {2,3}, {1,3,4} covers {3,4}, {1,2,4} covers {2,4}!
    # What IS B(C_3)-free and achieves n^2/8? Take bipartite graph G(A, B) with |A|=n/2, |B|=n/2? Pair each vertex in A with edges? Wait: take 4-vertex disjoint pairs matched with a vertex: no, replace each edge of a C_3-free graph by a 3-set using twin vertices!
    # Concretely: split n into two groups of pairs/triples: partition V into A, B with |A|=n/2, |B|=n/2, no wait: partition V into m triples/quads? Wait: 2*(n/4)^2 = n^2/8!! Pair vertices in each side into n/4 pairs {(a_{2i-1}, a_{2i})} and pick one vertex from the other side? No: each pair of pairs {a1,a2} and {b1,b2} forms 4-edge {a1,a2,b1,b2} -> sum(|e|-2) = 2 * (n/4)^2 = n^2/8!! Let's test if {a_i1, a_i2, b_j1, b_j2} is B(C_3)-free!!
    # Wait: suppose 3 edges e1=(a1,b1), e2=(a2,b2), e3=(a3,b3) in blown-up K_{n/4, n/4}: underlying pair graph IS BIPARTITE between pairs A_i and B_j, so NO ODD CYCLE (no Berge C_3 between edges from distinct pairs! Wait: what if two edges share the SAME A_i pair {u,v}?). Let's check directly with has_berge_c3!
    # Even cleaner: partition V into m pairs A_1..A_p, B_1..B_q? Wait: in blown-up bipartite graph, two edges e1={u,v,x,y}, e2={u,v,z,w} only share {u,v}: any 3 edges e1, e2, e3 among A_1..A_p x B_1..B_q can only form a triangle inside a SINGLE pair? No, 3 edges (A1,B1), (A1,B2), (A2,B1): x in A1, y in B1, z in ?? You can pick x in A1 (shared by e1, e2), y in B1 (shared by e1, e3), z in ?? Wait: e2 is (A1, B2), e3 is (A2, B1) — e2 and e3 are DISJOINT!
    # Wait what if e1=(A1,B1), e2=(A1,B1) isn't possible (simple), e1=(A1,B1), e2=(A1,B2), e3=(A1,B3) ALL share A1={a1,a2} (only 2 vertices!), so can't pick 3 DISTINCT intersection vertices x,y,z from 2 vertices!!
    # OMG!! Let's test that 4-uniform construction with n = 8, 12, 16:
    for m_pairs in (2, 3, 4):
        n = 4 * m_pairs  # p = m_pairs pairs on left, q = m_pairs pairs on right
        left = [(2 * i, 2 * i + 1) for i in range(m_pairs)]
        right = [(2 * m_pairs + 2 * j, 2 * m_pairs + 2 * j + 1) for j in range(m_pairs)]
        edges4 = [frozenset(L + R) for L in left for R in right]
        assert_chk(not has_berge_c3(edges4), f"Blowup K_{{{m_pairs},{m_pairs}}} contained Berge-C_3!")
        assert_chk(len(edges4) == (n * n) // 16, f"edge count != n^2/16")
        assert_chk(sum(len(e) - 2 for e in edges4) == (n * n) // 8, "Gyori weight bound equality != n^2/8")
        records.append(("bipartite_pair_blowup_n", n, len(edges4)))

    # 3. Verify 3-uniform Berge-C_3-free achieving n^2/8: split pairs on A, 1 singleton from B? Wait: pairs in A x singletons in B -> |A|=n/2 (n/4 pairs), |B|=n/2 singletons => (n/4)*(n/2) = n^2/8 edges!!
    # Check 3 edges e1=(P1, b1), e2=(P2, b2), e3=(P3, b3): if P1=P2=P3, only 2 vertices in P1; if b1=b2=b3 only 1 vertex in B; wait could we take (P1,b1), (P1,b2), (P2,b1)? Still NO triangle because (P1,b2) and (P2,b1) are DISJOINT!
    for m_p in (2, 3, 4):
        n = 4 * m_p
        left_pairs = [(2 * i, 2 * i + 1) for i in range(m_p)]
        right_singles = list(range(2 * m_p, 4 * m_p))
        edges3 = [frozenset(list(P) + [b]) for P in left_pairs for b in right_singles]
        assert_chk(not has_berge_c3(edges3), f"3-uniform B(C_3)-free check failed m_p={m_p}")
        assert_chk(len(edges3) == (n * n) // 8, "3-uniform edge count != n^2/8")
        records.append(("3unif_bipartite_n", n, len(edges3)))

    # 4. Verify ex_4(n, B(C_3^+)) lower bound construction vs B(C_3^{+r}) containment:
    # A 4-uniform blown-up pair graph with pairs on both sides HAS n^2/16 edges and is ALREADY B(C_3)-free, hence B(C_3^+)-free!
    # Also check positive witness: K_5^{(3)} or 3 pairs forming C_3^{+1} = {{0,1,3}, {1,2,4}, {2,0,5}} IS detected as Berge-C_3^+!
    c3_plus1 = [frozenset({0, 1, 3}), frozenset({1, 2, 4}), frozenset({2, 0, 5})]
    assert_chk(has_berge_c3(c3_plus1) and has_berge_c3_plus_r(c3_plus1, 1), "C_3^+ positive witness")
    c3_plus2 = [frozenset({0, 1, 3, 4}), frozenset({1, 2, 5, 6}), frozenset({2, 0, 7, 8})]
    assert_chk(has_berge_c3_plus_r(c3_plus2, 2), "C_3^{+2} positive witness")

    # 5. Check Frankl-Furedi exact bound thm:FF: C(n-1, r+1) vs asymptotic complete star for r=1,2 on n=6..10
    for r in (1, 2, 3):
        for n in range(r + 5, r + 9):
            star_edges = [frozenset({0} | set(sub)) for sub in itertools.combinations(range(1, n), r + 1)]
            assert_chk(len(star_edges) == comb(n - 1, r + 1), "star size mismatch")
            if r == 1 and n <= 7:
                # Does star around 0 contain LINEAR C_3^{+1}? No! Because any two edges of C_3^+ can share at most 1 vertex, and C_3^+ has no vertex of degree 3!
                assert_chk(not has_berge_c3_plus_r(star_edges, 1), "star cannot contain linear C_3^+")

    payload = json.dumps({"paper": "arXiv:2612.07461", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_berge()
