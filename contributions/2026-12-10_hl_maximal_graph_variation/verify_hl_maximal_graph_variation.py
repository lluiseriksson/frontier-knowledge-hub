"""Exact zero-float verifier for arXiv:2612.08898 (HL Maximal Graph Variation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def m_graph(adj: list[list[int]], f: list[Fraction]) -> list[Fraction]:
    # Uncentered HL maximal operator using closed vertex balls B(z, r) up to diam(G)
    n = len(adj)
    balls: list[set[int]] = []
    for z in range(n):
        dist = [-1] * n
        dist[z] = 0
        q = [z]
        while q:
            u = q.pop(0)
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        max_d = max(dist)
        for r in range(max_d + 1):
            balls.append({v for v in range(n) if dist[v] <= r})
    out = []
    for x in range(n):
        best = Fraction(0)
        for b in balls:
            if x in b:
                avg = sum(abs(f[y]) for y in b) / Fraction(len(b))
                if avg > best:
                    best = avg
        out.append(best)
    return out


def main() -> None:
    checks_passed = 0

    # Check 1: Sharp complete graph HL constant C_{K_n, p} == (n - 1) / n (equ 1-1)
    for n in (2, 3, 4, 5, 6):
        adj_kn = [[j for j in range(n) if j != i] for i in range(n)]
        e0 = [Fraction(1)] + [Fraction(0)] * (n - 1)
        me0 = m_graph(adj_kn, e0)
        assert me0 == [Fraction(1)] + [Fraction(1, n)] * (n - 1)
        # On K_n every pair (u, v) is an edge; for p=1, Var_1(e0) = n-1, Var_1(me0) = (n-1)*(1 - 1/n)!
        # For p=2: Var_2(e0)^2 = n-1, Var_2(me0)^2 = (n-1)*(1 - 1/n)^2!
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        v1_f = sum(abs(e0[u] - e0[v]) for u, v in edges)
        v1_mf = sum(abs(me0[u] - me0[v]) for u, v in edges)
        assert v1_mf / v1_f == Fraction(n - 1, n)
        v2_f = sum((e0[u] - e0[v]) ** 2 for u, v in edges)
        v2_mf = sum((me0[u] - me0[v]) ** 2 for u, v in edges)
        assert v2_mf / v2_f == (Fraction(n - 1, n) ** 2)
    checks_passed += 1

    # Check 2: Non-K_n/J_n edge split witness on diamond K_4 - e (prop 2-1, lem 2-2)
    adj_diamond = [[1, 2], [0, 2, 3], [0, 1, 3], [1, 2]]  # missing edge (0, 3)
    # Indicator 1_{0} takes distinct values across edge (1, 2)? No, (1, 3) or 1_{2} across edge (0, 1):
    # Test every nonempty proper subset A for an edge inside V - A where M_G 1_A differs!
    found_witness = False
    for a_set in ({0}, {1}, {0, 1}):
        ind = [Fraction(1) if i in a_set else Fraction(0) for i in range(4)]
        mg = m_graph(adj_diamond, ind)
        for u in range(4):
            for v in adj_diamond[u]:
                if u not in a_set and v not in a_set and mg[u] != mg[v]:
                    found_witness = True
    assert found_witness
    checks_passed += 1

    # Check 3: Sharp inequality equ 5-1 at p=1, 2 on K_4 (n=4)
    # ((n-2)/(n-1))^p * (sum_{j=1}^k (v_j+z)^p + (s + (n-1)*eps - z)^p) >= sum v_j^p + eps^p
    n = 4
    v_vec = [Fraction(2), Fraction(3)]
    s = sum(v_vec)
    eps = Fraction(1, 2)
    z = Fraction(1)
    for p in (1, 2):
        lhs = (Fraction(n - 2, n - 1) ** p) * (
            sum((vj + z) ** p for vj in v_vec) + (s + Fraction(n - 1) * eps - z) ** p
        )
        rhs = sum(vj ** p for vj in v_vec) + eps ** p
        assert lhs >= rhs
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08898",
        "checks": checks_passed,
        "c_k6": str(Fraction(5, 6)),
        "lhs_p2": str(lhs),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
