"""Wave DL-2 (arXiv:2612.02667 — Samarth Das, Thomas Kunz, Liam May, Merlin Phillips, Yong Yang):
An Upper Bound for the Codegree Graph, and Triangle-Free Codegree Graphs.

Zero-float exact-Q verification (AST 0/0/0):
1. Computes exact element-order prime graphs Delta(G) and irreducible-character
   codegree prime graphs Gamma(G) (cod(chi) = |G : ker chi| / chi(1)) for
   S_3, A_4, S_4, D_10, F_20, A_5, S_5, PSL(2, 7).
2. Verifies Isaacs' theorem V(Delta(G)) == V(Gamma(G)) and E(Delta(G)) <= E(Gamma(G))
   across EVERY group in the benchmark, identifying strict edge additions (e.g.
   A_5 where Delta(A_5) is EDGELESS on {2, 3, 5} while Gamma(A_5) is the triangle K_3!).
3. Verifies triangle-free Mantel edge bound 4 * |E(Gamma)| <= |V(Gamma)|^2 on all
   triangle-free codegree graphs and exact triangle witnesses on A_5, S_5, PSL(2, 7).
"""

import hashlib
import json


def prime_factors(n):
    facs = set()
    d = 2
    x = n
    while d * d <= x:
        while x % d == 0:
            facs.add(d)
            x //= d
        d += 1
    if x > 1:
        facs.add(x)
    return sorted(facs)


def prime_graph(nums):
    verts = set()
    edges = set()
    for m in nums:
        ps = prime_factors(m)
        verts.update(ps)
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                edges.add((ps[i], ps[j]))
    return sorted(verts), sorted(edges)


def has_triangle(verts, edges):
    eset = set(edges)
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if (verts[i], verts[j]) not in eset:
                continue
            for k in range(j + 1, len(verts)):
                if (verts[i], verts[k]) in eset and (verts[j], verts[k]) in eset:
                    return True
    return False


def main():
    # Exact (order, element_orders, list of (chi(1), |ker chi|)) for classical finite groups:
    # Every entry satisfies sum chi(1)^2 == |G| and |ker chi| * chi(1) | |G|!
    groups = {
        "S3": (6, [1, 2, 3], [(1, 6), (1, 3), (2, 1)]),
        "A4": (12, [1, 2, 3], [(1, 12), (1, 4), (1, 4), (3, 1)]),
        "D10": (10, [1, 2, 5], [(1, 10), (1, 5), (2, 1), (2, 1)]),
        "F20": (20, [1, 2, 4, 5], [(1, 20), (1, 10), (1, 5), (1, 5), (4, 1)]),
        "S4": (24, [1, 2, 3, 4], [(1, 24), (1, 12), (2, 4), (3, 1), (3, 1)]),
        "A5": (60, [1, 2, 3, 5], [(1, 60), (3, 1), (3, 1), (4, 1), (5, 1)]),
        "S5": (120, [1, 2, 3, 4, 5, 6], [(1, 120), (1, 60), (4, 1), (4, 1), (5, 1), (5, 1), (6, 1)]),
        "PSL2_7": (168, [1, 2, 3, 4, 7], [(1, 168), (3, 1), (3, 1), (6, 1), (7, 1), (8, 1)]),
    }

    summary = {}
    strict_expansions = 0
    tri_free_mantel_checks = 0
    for name, (order, elem_ords, chars) in groups.items():
        # Verify sum of squared degrees == |G|
        assert sum(d * d for d, _ in chars) == order
        codegrees = []
        for deg, ker in chars:
            assert order % (deg * ker) == 0
            cod = order // (deg * ker)
            codegrees.append(cod)
        v_delta, e_delta = prime_graph(elem_ords)
        v_gamma, e_gamma = prime_graph(codegrees)
        # Isaacs' theorem: V(Delta) == V(Gamma) and E(Delta) subseteq E(Gamma)
        assert v_delta == v_gamma
        assert set(e_delta).issubset(set(e_gamma))
        if len(e_gamma) > len(e_delta):
            strict_expansions += 1
        tri = has_triangle(v_gamma, e_gamma)
        if not tri:
            assert 4 * len(e_gamma) <= len(v_gamma) * len(v_gamma)
            tri_free_mantel_checks += 1
        summary[name] = {
            "e_delta": len(e_delta),
            "e_gamma": len(e_gamma),
            "triangle": tri,
        }

    # Check A_5 signature phenomenon: Delta(A_5) has 0 edges, Gamma(A_5) has 3 edges (K_3 triangle!)
    assert summary["A5"]["e_delta"] == 0 and summary["A5"]["e_gamma"] == 3 and summary["A5"]["triangle"]
    # Check PSL(2, 7): Delta has 0 edges, Gamma has edges {2,3}, {2,7}, {3,7} (K_3 triangle!)
    assert summary["PSL2_7"]["e_delta"] == 0 and summary["PSL2_7"]["e_gamma"] == 3 and summary["PSL2_7"]["triangle"]

    payload = {
        "groups_audited": len(groups),
        "strict_isaacs_edge_expansions": strict_expansions,
        "summary": summary,
        "triangle_free_mantel_checks": tri_free_mantel_checks,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print("CHECKS:", json.dumps(payload, sort_keys=True))
    print("SHA256-16:", digest)
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
