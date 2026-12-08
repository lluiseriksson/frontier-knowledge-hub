#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10976 (deblais Network Simplex for OT)."""

from fractions import Fraction
import hashlib


def solve_ot_network_simplex_exact(a, b, cost):
    """Exact rational transportation simplex with perturbation-free spanning tree."""
    n, m = len(a), len(b)
    assert sum(a) == sum(b)
    # Northwest corner initial basis tree (handles degeneracy explicitly via tree edges)
    P = [[Fraction(0)] * m for _ in range(n)]
    basis = set()
    rem_a, rem_b = list(a), list(b)
    i = j = 0
    while i < n and j < m:
        flow = min(rem_a[i], rem_b[j])
        P[i][j] = flow
        basis.add((i, j))
        rem_a[i] -= flow
        rem_b[j] -= flow
        if rem_a[i] == 0 and rem_b[j] == 0:
            if i + 1 < n:
                i += 1
            elif j + 1 < m:
                j += 1
            else:
                break
        elif rem_a[i] == 0:
            i += 1
        else:
            j += 1
    assert len(basis) == n + m - 1

    def compute_potentials():
        adj = {("r", ii): [] for ii in range(n)}
        adj.update({("c", jj): [] for jj in range(m)})
        for ii, jj in basis:
            adj[("r", ii)].append(("c", jj))
            adj[("c", jj)].append(("r", ii))
        f = [None] * n
        g = [None] * m
        f[0] = Fraction(0)
        q = [("r", 0)]
        while q:
            u = q.pop()
            kind, idx = u
            for v in adj[u]:
                vk, vi = v
                if kind == "r" and g[vi] is None:
                    g[vi] = cost[idx][vi] - f[idx]
                    q.append(v)
                elif kind == "c" and f[vi] is None:
                    f[vi] = cost[vi][idx] - g[idx]
                    q.append(v)
        return f, g

    def find_cycle(enter_edge):
        ei, ej = enter_edge
        # DFS from ("r", ei) to ("c", ej) in basis tree
        adj = {("r", ii): [] for ii in range(n)}
        adj.update({("c", jj): [] for jj in range(m)})
        for ii, jj in basis:
            adj[("r", ii)].append(("c", jj))
            adj[("c", jj)].append(("r", ii))
        parent = {("r", ei): None}
        stack = [("r", ei)]
        while stack:
            u = stack.pop()
            if u == ("c", ej):
                break
            for v in adj[u]:
                if v not in parent:
                    parent[v] = u
                    stack.append(v)
        path = []
        cur = ("c", ej)
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
        # Path goes r_ei -> c -> r -> ... -> c_ej; edges alternate - (leaving candidate) and +
        edges = []
        for idx in range(len(path) - 1):
            u, v = path[idx], path[idx + 1]
            e = (u[1], v[1]) if u[0] == "r" else (v[1], u[1])
            sign = -1 if idx % 2 == 0 else +1
            edges.append((e, sign))
        edges.append((enter_edge, +1))
        return edges

    while True:
        f, g = compute_potentials()
        best_e = None
        best_rc = Fraction(0)
        for ii in range(n):
            for jj in range(m):
                rc = cost[ii][jj] - f[ii] - g[jj]
                if rc < best_rc:
                    best_rc = rc
                    best_e = (ii, jj)
        if best_e is None:
            return P, f, g
        cyc = find_cycle(best_e)
        neg_edges = [e for e, sgn in cyc if sgn == -1]
        leave_e = min(neg_edges, key=lambda e: P[e[0]][e[1]])
        theta = P[leave_e[0]][leave_e[1]]
        for e, sgn in cyc:
            P[e[0]][e[1]] += sgn * theta
        basis.remove(leave_e)
        basis.add(best_e)


def check_ot_duality_and_centering():
    checks = 0
    instances = [
        (
            [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
            [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
            [(Fraction(0), Fraction(0)), (Fraction(2), Fraction(1)), (Fraction(-1), Fraction(3))],
            [(Fraction(1), Fraction(1)), (Fraction(3), Fraction(0)), (Fraction(0), Fraction(-2))],
            (Fraction(3, 2), Fraction(-1, 2)),
        ),
        (
            [Fraction(2, 5), Fraction(3, 10), Fraction(3, 10)],
            [Fraction(1, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 5)],
            [(Fraction(-1), Fraction(2)), (Fraction(1), Fraction(0)), (Fraction(2), Fraction(-1))],
            [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(2)), (Fraction(-2), Fraction(1)), (Fraction(2), Fraction(2))],
            (Fraction(-2), Fraction(1)),
        ),
    ]
    for a, b, xs, ys, delta in instances:
        n, m = len(a), len(b)
        cost = [[sum((xs[i][k] - ys[j][k]) ** 2 for k in range(2)) for j in range(m)] for i in range(n)]
        P, f, g = solve_ot_network_simplex_exact(a, b, cost)
        # Check primal feasibility, dual feasibility, strong duality, complementary slackness
        for i in range(n):
            assert sum(P[i][j] for j in range(m)) == a[i]
            checks += 1
        for j in range(m):
            assert sum(P[i][j] for i in range(n)) == b[j]
            checks += 1
        primal = sum(P[i][j] * cost[i][j] for i in range(n) for j in range(m))
        dual = sum(a[i] * f[i] for i in range(n)) + sum(b[j] * g[j] for j in range(m))
        assert primal == dual
        checks += 1
        for i in range(n):
            for j in range(m):
                assert P[i][j] >= 0
                rc = cost[i][j] - f[i] - g[j]
                assert rc >= 0
                assert P[i][j] * rc == 0
                checks += 1

        # Exact centering formula eq:center: x'_i = x_i - delta => cost = c'_ij + s_i + t_j
        xp = [(x[0] - delta[0], x[1] - delta[1]) for x in xs]
        norm_d = delta[0] ** 2 + delta[1] ** 2
        s = [2 * (xp[i][0] * delta[0] + xp[i][1] * delta[1]) + norm_d for i in range(n)]
        t = [-2 * (ys[j][0] * delta[0] + ys[j][1] * delta[1]) for j in range(m)]
        cost_c = [[sum((xp[i][k] - ys[j][k]) ** 2 for k in range(2)) for j in range(m)] for i in range(n)]
        for i in range(n):
            for j in range(m):
                assert cost[i][j] == cost_c[i][j] + s[i] + t[j]
                checks += 1
        P2, f2, g2 = solve_ot_network_simplex_exact(a, b, cost_c)
        primal2 = sum(P2[i][j] * cost_c[i][j] for i in range(n) for j in range(m))
        assert primal2 + sum(a[i] * s[i] for i in range(n)) + sum(b[j] * t[j] for j in range(m)) == primal
        checks += 1

        # Exact box reduced-cost lower bound eq:box on B = {0, 1}
        B = [0, 1]
        G_B = max(g[j] for j in B)
        bx_lo = [min(ys[j][k] for j in B) for k in range(2)]
        bx_hi = [max(ys[j][k] for j in B) for k in range(2)]
        for i in range(n):
            dist_sq = sum(
                (bx_lo[k] - xs[i][k]) ** 2 if xs[i][k] < bx_lo[k]
                else ((xs[i][k] - bx_hi[k]) ** 2 if xs[i][k] > bx_hi[k] else Fraction(0))
                for k in range(2)
            )
            min_rc = min(cost[i][j] - f[i] - g[j] for j in B)
            assert min_rc >= dist_sq - f[i] - G_B
            checks += 1
    return checks


def main():
    total = check_ot_duality_and_centering()
    payload = f"2612.10976|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
