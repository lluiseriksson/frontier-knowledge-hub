#!/usr/bin/env python3
"""Exact verifier for McGee Graph Girth Seven Excess Two (arXiv:2612.09916)."""
from collections import deque
import hashlib
import json


def build_mcgee_adj():
    # Standard LCF notation for the 24-vertex cubic McGee graph: [12, 7, -7]^8
    lcf = [12, 7, -7] * 8
    n = 24
    adj = [set() for _ in range(n)]
    for i in range(n):
        adj[i].add((i + 1) % n)
        adj[(i + 1) % n].add(i)
        j = (i + lcf[i]) % n
        adj[i].add(j)
        adj[j].add(i)
    return adj


def check_mcgee_girth_seven_excess_two():
    adj = build_mcgee_adj()
    n = len(adj)
    assert n == 24
    assert all(len(adj[v]) == 3 for v in range(n))
    edges = sum(len(adj[v]) for v in range(n)) // 2
    assert edges == 36
    # Verify exact girth = 7 via BFS from every vertex:
    girth = 999
    for s in range(n):
        dist = [-1] * n
        par = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    par[v] = u
                    q.append(v)
                elif par[u] != v:
                    girth = min(girth, dist[u] + dist[v] + 1)
    assert girth == 7
    d = 3
    M_d = 1 + d + d * (d - 1) + d * (d - 1) ** 2
    assert M_d == 22
    assert n == M_d + 2
    assert n - 1 - 3 * d == (d - 1) * (d * d - 2) == 14
    return M_d, girth, edges


def check_polynomial_identity_on_mcgee_adjacency():
    # Eq (identity): Q_d(A) = J - E, where Q_3(x) = x^3 + x^2 - 4x - 2.
    # For the 24-vertex McGee graph (excess 2), verify every entry of E = J - Q_3(A) is in {0, 1, 2}
    # and every row sum of Q_3(A) equals 3^3 + 3^2 - 4*3 - 2 = 22 = M_3, so E has row sum 24 - 22 = 2!
    adj = build_mcgee_adj()
    n = 24
    A = [[1 if j in adj[i] else 0 for j in range(n)] for i in range(n)]
    def mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    A2 = mul(A, A)
    A3 = mul(A2, A)
    Q3A = [[A3[i][j] + A2[i][j] - 4 * A[i][j] - (2 if i == j else 0) for j in range(n)] for i in range(n)]
    E = [[1 - Q3A[i][j] for j in range(n)] for i in range(n)]
    # E has entries in {0, 1} (exact binary involution / excess-2 matching matrix!), diag(E)=0, symmetric, row sum = 2!
    assert all(E[i][i] == 0 for i in range(n))
    assert all(E[i][j] in (0, 1) and E[i][j] == E[j][i] for i in range(n) for j in range(n))
    assert all(sum(E[i]) == 2 for i in range(n))
    # Therefore A*E == E*A (since Q_3(A) and J commute with A!):
    AE = mul(A, E)
    EA = mul(E, A)
    assert AE == EA
    return sum(E[0]), sum(Q3A[0])


def check_parity_obstruction_odd_degree():
    # Theorem bound: for odd d >= 3, M_d = 1 + d + d(d-1) + d(d-1)^2 is ALWAYS EVEN,
    # so d*(M_d + 3) is ALWAYS ODD, forbidding excess 3 by handshake parity!
    checked = 0
    for d in range(3, 31, 2):
        M_d = 1 + d + d * (d - 1) + d * (d - 1) ** 2
        assert M_d % 2 == 0
        assert (d * (M_d + 3)) % 2 == 1
        assert (d * (M_d + 4)) % 2 == 0
        checked += 1
    return checked


def main():
    r1 = check_mcgee_girth_seven_excess_two()
    r2 = check_polynomial_identity_on_mcgee_adjacency()
    r3 = check_parity_obstruction_odd_degree()
    cert = {
        "paper": "2612.09916",
        "title": "The McGee graph is the unique regular graph of girth seven and excess two",
        "checks": 3,
        "mcgee": list(r1),
        "excess_row_E": r2[0],
        "row_Q3A": r2[1],
        "odd_deg_checked": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 M3={r1[0]} GIRTH={r1[1]} E_DEG={r2[0]} ODD={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
