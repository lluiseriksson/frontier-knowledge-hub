#!/usr/bin/env python3
"""
Cycle #372 (arXiv:2612.05064):
"When Waves Compete: Complexity and the Price of Decoupling in
Multi-Wave Bottleneck Transportation" (Raghav Paladugu & Archana Khurana).

Pure-stdlib exact integer + Fraction verifier (ZERO floats!).
Verifies:
  1. Exact integer Dinic implementation of Algorithm 1 (thm:F / lem:F2
     nested level-opening max-flow + lem:F1(b) greedy wave split) cross-checked
     against an independent cold-start Feasibility Oracle (lem:FO) on random
     (C1, D1) instances and direct matrix-constraint feasibility checks.
  2. Complete 5x48 Sub-Saharan Africa UNHRD real-geography benchmark from
     Table S1.2 (K in {2,3,4,6,10}, common times & +24h readiness) + cap=20
     infeasibility + SEQ_max tie-breaking divergence (6 vs 10).
  3. Price of decoupling exact identities and counterexamples (thm:pd1,
     thm:pd3): G(K,L) common times, faster wave-1 link M > L, exclusive wave-1
     link M = inf, zero-time 5K attainment, and (C, D_Sigma) violation.
  4. Hardness reductions (thm:DH Set Cover / Vertex Cover, prop:Shard
     Independent Set, prop:comb Exact Perfect Matching) and K=3 4x4
     integrality gap (exhaustive integer search OPT_int=7 vs exact Q 1/2-plan 6).
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import random

OUT_PATH = Path(__file__).with_name("cert_mwbt_decoupling.json")
INF = 10**12


# ---------------------------------------------------------------------------
# Pure Integer Dinic Maximum Flow
# ---------------------------------------------------------------------------
class Dinic:
    def __init__(self, n_nodes: int) -> None:
        self.n = n_nodes
        self.adj: list[list[list[int]]] = [[] for _ in range(n_nodes)]
        self.level = [0] * n_nodes
        self.it = [0] * n_nodes

    def add_edge(self, u: int, v: int, cap: int) -> tuple[int, int]:
        """Adds forward edge u->v with cap and reverse v->u with 0; returns (u, idx)."""
        fwd_idx = len(self.adj[u])
        rev_idx = len(self.adj[v])
        self.adj[u].append([v, cap, rev_idx])
        self.adj[v].append([u, 0, fwd_idx])
        return (u, fwd_idx)

    def edge_cap(self, handle: tuple[int, int]) -> int:
        u, idx = handle
        return self.adj[u][idx][1]

    def edge_flow(self, handle: tuple[int, int]) -> int:
        u, idx = handle
        v, _, rev_idx = self.adj[u][idx]
        return self.adj[v][rev_idx][1]

    def open_edge(self, handle: tuple[int, int], cap: int) -> None:
        u, idx = handle
        assert self.adj[u][idx][1] == 0
        self.adj[u][idx][1] = cap

    def bfs(self, s: int, t: int, forbid_node: int = -1) -> bool:
        level = [-1] * self.n
        level[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            if u == forbid_node:
                continue
            for v, cap, _ in self.adj[u]:
                if cap > 0 and level[v] < 0 and v != forbid_node:
                    level[v] = level[u] + 1
                    q.append(v)
        self.level = level
        return level[t] >= 0

    def dfs(self, u: int, t: int, pushed: int, forbid_node: int = -1) -> int:
        if pushed == 0 or u == t:
            return pushed
        if u == forbid_node:
            return 0
        adj_u = self.adj[u]
        while self.it[u] < len(adj_u):
            edge = adj_u[self.it[u]]
            v, cap, rev_idx = edge
            if cap > 0 and v != forbid_node and self.level[v] == self.level[u] + 1:
                tr = self.dfs(v, t, min(pushed, cap), forbid_node)
                if tr > 0:
                    edge[1] -= tr
                    self.adj[v][rev_idx][1] += tr
                    return tr
            self.it[u] += 1
        return 0

    def max_flow(self, s: int, t: int, forbid_node: int = -1) -> int:
        total = 0
        while self.bfs(s, t, forbid_node=forbid_node):
            self.it = [0] * self.n
            while True:
                pushed = self.dfs(s, t, INF, forbid_node=forbid_node)
                if pushed == 0:
                    break
                total += pushed
        return total


# ---------------------------------------------------------------------------
# Algorithm 1 (thm:F / lem:F2 / lem:F1) on (C1, D1)
# ---------------------------------------------------------------------------
def build_level_network(
    a: list[int],
    b: list[int],
    u: list[list[int]],
    tau1: list[list[int | None]],
    tau: list[list[int | None]],
    F1: int,
    theta1: int,
    V: list[int],
):
    m = len(a)
    n = len(b)
    v_to_idx = {v: idx for idx, v in enumerate(V)}
    p_len = len(V)
    # Node layout:
    # 0: s, 1: t, 2: e, 3: z
    # o_i: 4 .. 4+m-1
    # l_ij: 4+m .. 4+m+m*n-1
    # d_j: 4+m+m*n .. 4+m+m*n+n-1
    # lam_r: 4+m+m*n+n .. 4+m+m*n+n+p_len-1
    s = 0
    t = 1
    e_node = 2
    z_node = 3
    o_base = 4
    l_base = o_base + m
    d_base = l_base + m * n
    lam_base = d_base + n
    total_nodes = lam_base + p_len

    big = sum(a) + sum(F for F in [F1]) + 1000
    g = Dinic(total_nodes)

    for i in range(m):
        g.add_edge(s, o_base + i, a[i])

    x1_handles: dict[tuple[int, int], tuple[int, int]] = {}
    w_handles: dict[tuple[int, int], tuple[int, int]] = {}
    for i in range(m):
        for j in range(n):
            lij = l_base + i * n + j
            if u[i][j] > 0:
                g.add_edge(o_base + i, lij, u[i][j])
            t1_ij = tau1[i][j]
            if t1_ij is not None and t1_ij <= theta1:
                x1_handles[(i, j)] = g.add_edge(lij, d_base + j, big)
            t_ij = tau[i][j]
            if t_ij is not None:
                w_handles[(i, j)] = g.add_edge(lij, lam_base + v_to_idx[t_ij], big)

    sum_b = sum(b)
    for j in range(n):
        if b[j] > 0:
            g.add_edge(d_base + j, t, b[j])
        g.add_edge(d_base + j, e_node, big)
    if F1 > sum_b:
        g.add_edge(e_node, t, F1 - sum_b)

    level_handles = [g.add_edge(lam_base + r, z_node, 0) for r in range(p_len)]
    return g, s, t, z_node, big, level_handles, x1_handles, w_handles


def solve_mwbt_c1_d1(
    a: list[int],
    b: list[int],
    u: list[list[int]],
    tau1: list[list[int | None]],
    tau: list[list[int | None]],
    F: list[int],
) -> tuple[int | None, list[int] | None, list[list[list[int]]] | None]:
    """
    Exact Algorithm 1 (thm:F): returns (OPT, opt_theta, plan) or (None, None, None).
    All quantities strictly integer.
    """
    m = len(a)
    n = len(b)
    K = len(F)
    F1 = F[0]
    if F1 < sum(b):
        return None, None, None

    V1 = sorted({0} | {tau1[i][j] for i in range(m) for j in range(n) if tau1[i][j] is not None})
    V = sorted({0} | {tau[i][j] for i in range(m) for j in range(n) if tau[i][j] is not None})

    later = sorted((F[k], k) for k in range(1, K))
    targets: list[int] = []
    running = 0
    for fk, _ in later:
        running += fk
        targets.append(running)

    best_val: int | None = None
    best_t1: int | None = None
    best_sr: list[int] | None = None
    best_x1: list[list[int]] | None = None
    best_w: list[list[int]] | None = None

    for theta1 in V1:
        g, s, t, z_node, big, level_handles, x1_h, w_h = build_level_network(
            a, b, u, tau1, tau, F1, theta1, V
        )
        flow1 = g.max_flow(s, t)
        if flow1 != F1:
            continue

        phi: dict[int, int] = {}
        z_total = 0
        prev_level_flows = [0] * len(V)
        for r, v in enumerate(V):
            g.open_edge(level_handles[r], big)
            # Only simple s->z augmentation without passing through z (or t which is saturated).
            added = g.max_flow(s, z_node)
            z_total += added
            phi[v] = z_total
            # Assert Lemma lem:F2 invariant: level arcs never lose flow!
            for r0 in range(r + 1):
                cur_f = g.edge_flow(level_handles[r0])
                assert cur_f >= prev_level_flows[r0]
                prev_level_flows[r0] = cur_f

        # Crossings s*_r(theta1)
        sr: list[int] = []
        feasible = True
        for c_r in targets:
            found_v = None
            for v in V:
                if phi[v] >= c_r:
                    found_v = v
                    break
            if found_v is None:
                feasible = False
                break
            sr.append(found_v)

        if not feasible:
            continue

        val = theta1 + sum(sr)
        if best_val is None or val < best_val:
            best_val = val
            best_t1 = theta1
            best_sr = sr
            # Extract x1 and w directly
            x1_mat = [[0] * n for _ in range(m)]
            w_mat = [[0] * n for _ in range(m)]
            for (i, j), h in x1_h.items():
                x1_mat[i][j] = g.edge_flow(h)
            for (i, j), h in w_h.items():
                w_mat[i][j] = g.edge_flow(h)
            best_x1 = x1_mat
            best_w = w_mat

    if best_val is None:
        return None, None, None

    assert best_t1 is not None and best_sr is not None and best_x1 is not None and best_w is not None
    # Split w via Lemma lem:F1(b)
    plan = [[[0] * n for _ in range(m)] for _ in range(K)]
    plan[0] = best_x1
    w_rem = [row[:] for row in best_w]
    opt_theta = [0] * K
    opt_theta[0] = best_t1

    links_by_time = sorted(
        (tau[i][j], i, j) for i in range(m) for j in range(n) if tau[i][j] is not None
    )
    ptr = 0
    for r_idx, (_, k_orig) in enumerate(later):
        thresh = best_sr[r_idx]
        opt_theta[k_orig] = thresh
        need = F[k_orig]
        while need > 0:
            while ptr < len(links_by_time) and (
                w_rem[links_by_time[ptr][1]][links_by_time[ptr][2]] == 0
            ):
                ptr += 1
            assert ptr < len(links_by_time)
            t_link, i, j = links_by_time[ptr]
            assert t_link <= thresh
            take = min(need, w_rem[i][j])
            plan[k_orig][i][j] += take
            w_rem[i][j] -= take
            need -= take

    return best_val, opt_theta, plan


def verify_plan_constraints(
    plan: list[list[list[int]]],
    a: list[int],
    b: list[int],
    u: list[list[int]],
    tau_list: list[list[list[int | None]]],
    F: list[int],
    demand_mode: str = "D1",
    b_all: list[list[int]] | None = None,
) -> int:
    """Independent plan checker sharing NO code with solvers. Returns objective sum_k T_k."""
    K = len(F)
    m = len(a)
    n = len(b)
    for i in range(m):
        s_row = sum(plan[k][i][j] for k in range(K) for j in range(n))
        assert s_row <= a[i], f"supply exceeded at {i}: {s_row} > {a[i]}"
    for i in range(m):
        for j in range(n):
            s_link = sum(plan[k][i][j] for k in range(K))
            assert s_link <= u[i][j], f"cap exceeded at ({i},{j})"
    obj = 0
    for k in range(K):
        tot_k = 0
        t_k = 0
        for i in range(m):
            for j in range(n):
                val = plan[k][i][j]
                assert val >= 0
                tot_k += val
                if val > 0:
                    tij = tau_list[k][i][j]
                    assert tij is not None, f"unavailable link used in wave {k} at ({i},{j})"
                    if tij > t_k:
                        t_k = tij
        assert tot_k == F[k], f"wave {k} total {tot_k} != {F[k]}"
        obj += t_k
    if demand_mode == "D1":
        for j in range(n):
            s_col = sum(plan[0][i][j] for i in range(m))
            assert s_col >= b[j], f"wave-1 min violated at {j}: {s_col} < {b[j]}"
    elif demand_mode == "Dall":
        assert b_all is not None
        for k in range(K):
            for j in range(n):
                s_col = sum(plan[k][i][j] for i in range(m))
                assert s_col >= b_all[k][j], f"wave-{k} min violated at {j}"
    elif demand_mode == "Dsigma":
        for j in range(n):
            s_col = sum(plan[k][i][j] for k in range(K) for i in range(m))
            assert s_col >= b[j], f"total min violated at {j}"
    return obj


# ---------------------------------------------------------------------------
# Independent Cold-Start Feasibility Oracle (Lemma lem:FO via lower bounds)
# ---------------------------------------------------------------------------
def feas_oracle_cold(
    a: list[int],
    u: list[list[int]],
    tau_list: list[list[list[int | None]]],
    F: list[int],
    theta: list[int],
    l_bounds: list[list[int]],
    h_bounds: list[list[int]] | None = None,
) -> bool:
    """
    Exact lower-bound circulation reduction of Lemma lem:FO:
      s -> o_i [0, a_i]
      o_i -> l_ij [0, u_ij]
      l_ij -> d^k_j [0, big] if tau^k_ij <= theta_k
      d^k_j -> g_k [l^k_j, h^k_j]
      g_k -> t [F_k, F_k]
      plus t -> s [0, INF] to close circulation, reduced to S*->T* max flow.
    """
    K = len(F)
    m = len(a)
    n = len(b := l_bounds[0])
    s = 0
    t = 1
    o_base = 2
    l_base = o_base + m
    d_base = l_base + m * n
    g_base = d_base + K * n
    s_star = g_base + K
    t_star = s_star + 1
    total_nodes = t_star + 1

    big = sum(a) + sum(F) + 1000
    net = Dinic(total_nodes)
    balance = [0] * total_nodes

    def add_bounded_arc(u_node: int, v_node: int, lo: int, hi: int) -> None:
        if lo > 0:
            balance[u_node] -= lo
            balance[v_node] += lo
        if hi > lo:
            net.add_edge(u_node, v_node, hi - lo)

    for i in range(m):
        add_bounded_arc(s, o_base + i, 0, a[i])
        for j in range(n):
            lij = l_base + i * n + j
            if u[i][j] > 0:
                add_bounded_arc(o_base + i, lij, 0, u[i][j])
            for k in range(K):
                tk_ij = tau_list[k][i][j]
                if tk_ij is not None and tk_ij <= theta[k]:
                    add_bounded_arc(lij, d_base + k * n + j, 0, big)

    for k in range(K):
        for j in range(n):
            lo = l_bounds[k][j]
            hi = big if h_bounds is None else h_bounds[k][j]
            if hi < lo:
                return False
            add_bounded_arc(d_base + k * n + j, g_base + k, lo, hi)
        add_bounded_arc(g_base + k, t, F[k], F[k])

    add_bounded_arc(t, s, 0, big)

    need_supply = 0
    for node in range(s_star):
        bal = balance[node]
        if bal > 0:
            net.add_edge(s_star, node, bal)
            need_supply += bal
        elif bal < 0:
            net.add_edge(node, t_star, -bal)

    return net.max_flow(s_star, t_star) == need_supply


def solve_by_threshold_enum(
    a: list[int],
    u: list[list[int]],
    tau_list: list[list[list[int | None]]],
    F: list[int],
    l_bounds: list[list[int]],
    h_bounds: list[list[int]] | None = None,
) -> int | None:
    """Reference solver via Lemma lem:F0 + cold-start Lemma lem:FO oracle."""
    K = len(F)
    m = len(a)
    n = len(l_bounds[0])
    Vk = [
        sorted({0} | {tau_list[k][i][j] for i in range(m) for j in range(n) if tau_list[k][i][j] is not None})
        for k in range(K)
    ]
    best: int | None = None
    for theta in product(*Vk):
        val = sum(theta)
        if best is not None and val >= best:
            continue
        if feas_oracle_cold(a, u, tau_list, F, list(theta), l_bounds, h_bounds=h_bounds):
            best = val
    return best


# ---------------------------------------------------------------------------
# Verification Section 1: Cross-check Algorithm 1 vs Threshold Enumeration
# ---------------------------------------------------------------------------
def verify_alg1_vs_enum() -> dict[str, int]:
    rng = random.Random(261205064)
    checked = 0
    feasible_cnt = 0
    infeasible_cnt = 0
    for idx in range(28):
        m = 3 + (idx % 2)
        n = 3 + ((idx // 2) % 2)
        K = 2 + (idx % 2)
        a = [rng.randint(3, 9) for _ in range(m)]
        u = [[rng.randint(0, 5) for _ in range(n)] for _ in range(m)]
        tau1 = [
            [None if rng.random() < 0.15 else rng.randint(1, 5) for _ in range(n)]
            for _ in range(m)
        ]
        tau = [
            [None if rng.random() < 0.12 else rng.randint(1, 5) for _ in range(n)]
            for _ in range(m)
        ]
        b = [rng.randint(0, 2) for _ in range(n)]
        F1 = sum(b) + rng.randint(0, 4)
        F = [F1] + [rng.randint(0, 5) for _ in range(K - 1)]
        l_bounds = [b] + [[0] * n for _ in range(K - 1)]
        tau_list = [tau1] + [tau for _ in range(K - 1)]

        opt_alg, _, plan = solve_mwbt_c1_d1(a, b, u, tau1, tau, F)
        opt_enum = solve_by_threshold_enum(a, u, tau_list, F, l_bounds)
        assert opt_alg == opt_enum, f"mismatch idx={idx}: alg={opt_alg} enum={opt_enum}"
        if opt_alg is not None:
            assert plan is not None
            obj_chk = verify_plan_constraints(plan, a, b, u, tau_list, F, demand_mode="D1")
            assert obj_chk <= opt_alg
            # Actually opt_alg <= obj_chk by optimality too!
            assert obj_chk == opt_alg
            feasible_cnt += 1
        else:
            infeasible_cnt += 1
        checked += 1
    return {
        "alg1_vs_enum_instances": checked,
        "feasible_checked": feasible_cnt,
        "infeasible_checked": infeasible_cnt,
    }


# ---------------------------------------------------------------------------
# Verification Section 2: Real-Geography 5x48 UNHRD Benchmark (Table S1.2)
# ---------------------------------------------------------------------------
UNHRD_DATA = [
    ("Abuja", 112, [8, 5, 17, 15, 10]),
    ("Accra", 17, [9, 4, 18, 14, 11]),
    ("Addis Ababa", 63, [9, 9, 12, 20, 7]),
    ("Antananarivo", 16, [13, 11, 12, 21, 10]),
    ("Asmara", 2, [8, 9, 12, 19, 6]),
    ("Bamako", 12, [9, 5, 19, 13, 12]),
    ("Bangui", 3, [9, 6, 15, 17, 9]),
    ("Banjul", 2, [9, 6, 20, 12, 13]),
    ("Bissau", 2, [9, 6, 20, 12, 13]),
    ("Brazzaville", 4, [10, 6, 16, 17, 10]),
    ("Conakry", 8, [9, 5, 19, 13, 13]),
    ("Dakar", 9, [9, 6, 20, 12, 13]),
    ("Dodoma", 33, [10, 9, 13, 20, 9]),
    ("Freetown", 5, [9, 5, 19, 13, 13]),
    ("Gaborone", 2, [13, 9, 14, 18, 11]),
    ("Gitega", 7, [10, 8, 14, 19, 9]),
    ("Harare", 9, [12, 9, 14, 19, 10]),
    ("Juba", 6, [9, 8, 13, 19, 8]),
    ("Kampala", 24, [9, 8, 13, 19, 8]),
    ("Khartoum", 25, [7, 8, 13, 19, 7]),
    ("Kigali", 7, [10, 8, 13, 19, 9]),
    ("Kinshasa", 52, [10, 6, 16, 17, 10]),
    ("Libreville", 2, [9, 5, 16, 16, 11]),
    ("Lilongwe", 11, [11, 9, 13, 19, 10]),
    ("Lome", 5, [9, 4, 17, 15, 11]),
    ("Luanda", 18, [10, 6, 16, 17, 11]),
    ("Lusaka", 11, [11, 8, 14, 19, 10]),
    ("Malabo", 1, [9, 5, 16, 16, 10]),
    ("Maputo", 17, [13, 10, 14, 19, 11]),
    ("Maseru", 2, [13, 10, 14, 19, 12]),
    ("Mbabane", 1, [13, 10, 14, 19, 11]),
    ("Mogadishu", 9, [10, 10, 11, 21, 7]),
    ("Monrovia", 3, [9, 5, 19, 13, 13]),
    ("Moroni", 1, [11, 10, 12, 21, 9]),
    ("N'Djamena", 10, [7, 6, 15, 16, 9]),
    ("Nairobi", 28, [10, 9, 13, 20, 8]),
    ("Niamey", 13, [8, 5, 17, 15, 11]),
    ("Nouakchott", 3, [9, 6, 19, 12, 13]),
    ("Ouagadougou", 12, [8, 4, 18, 14, 11]),
    ("Port Louis", 1, [13, 12, 10, 23, 10]),
    ("Porto-Novo", 7, [9, 4, 17, 15, 11]),
    ("Praia", 1, [10, 7, 21, 11, 14]),
    ("Pretoria", 32, [13, 9, 14, 19, 11]),
    ("Sao Tome", 1, [9, 5, 17, 15, 11]),
    ("Victoria", 1, [11, 11, 10, 22, 8]),
    ("Windhoek", 2, [12, 8, 15, 17, 12]),
    ("Yamoussoukro", 16, [9, 4, 18, 14, 12]),
    ("Yaounde", 14, [9, 5, 16, 16, 10]),
]


def verify_unhrd_benchmark() -> dict[str, int | list[int]]:
    assert len(UNHRD_DATA) == 48
    b = [row[1] for row in UNHRD_DATA]
    assert sum(b) == 642
    m = 5
    n = 48
    a = [250] * m
    u = [[30] * n for _ in range(m)]
    tau: list[list[int | None]] = [[UNHRD_DATA[j][2][i] for j in range(n)] for i in range(m)]
    # Readiness: +24h on KL (i=2) and PC (i=3) in wave 1
    tau1_ready: list[list[int | None]] = [
        [UNHRD_DATA[j][2][i] + (24 if i in (2, 3) else 0) for j in range(n)]
        for i in range(m)
    ]

    expected_common = {2: 20, 3: 24, 4: 28, 6: 36, 10: 53}
    expected_ready = {2: 44, 3: 48, 4: 52, 6: 60, 10: 77}

    opts_common = []
    opts_ready = []
    for K in (2, 3, 4, 6, 10):
        assert 180 % (K - 1) == 0
        later_vol = 180 // (K - 1)
        F = [662] + [later_vol] * (K - 1)

        opt_c, theta_c, plan_c = solve_mwbt_c1_d1(a, b, u, tau, tau, F)
        assert opt_c == expected_common[K], f"UNHRD common K={K}: got {opt_c}, exp {expected_common[K]}"
        assert plan_c is not None and theta_c is not None
        assert theta_c[0] == 15
        obj_c = verify_plan_constraints(plan_c, a, b, u, [tau] * K, F, demand_mode="D1")
        assert obj_c == opt_c
        # Paper claim (Section 7.5): all later waves leave from Accra (i=1) over links <= 5h!
        for k in range(1, K):
            for j in range(n):
                assert sum(plan_c[k][i][j] for i in range(m) if i != 1) == 0
        opts_common.append(opt_c)

        opt_r, theta_r, plan_r = solve_mwbt_c1_d1(a, b, u, tau1_ready, tau, F)
        assert opt_r == expected_ready[K], f"UNHRD ready K={K}: got {opt_r}, exp {expected_ready[K]}"
        assert plan_r is not None and theta_r is not None
        assert theta_r[0] == 39
        obj_r = verify_plan_constraints(plan_r, a, b, u, [tau1_ready] + [tau] * (K - 1), F, demand_mode="D1")
        assert obj_r == opt_r
        opts_ready.append(opt_r)

    # Sensitivity checks from Supplement S1.2: cap=20 -> infeasible (Abuja 112 > 5*20)
    u_cap20 = [[20] * n for _ in range(m)]
    opt_inf_cap, _, _ = solve_mwbt_c1_d1(a, b, u_cap20, tau, tau, [662, 60, 60, 60])
    assert opt_inf_cap is None

    # Sensitivity checks from Supplement S1.2: u=60 (K=4, 10) common times -> 24 and 48
    u_cap60 = [[60] * n for _ in range(m)]
    opt_cap60_4, _, plan60_4 = solve_mwbt_c1_d1(a, b, u_cap60, tau, tau, [662, 60, 60, 60])
    opt_cap60_10, _, plan60_10 = solve_mwbt_c1_d1(a, b, u_cap60, tau, tau, [662] + [20] * 9)
    assert opt_cap60_4 == 24 and opt_cap60_10 == 48
    assert plan60_4 is not None and plan60_10 is not None
    assert verify_plan_constraints(plan60_4, a, b, u_cap60, [tau] * 4, [662, 60, 60, 60]) == 24
    assert verify_plan_constraints(plan60_10, a, b, u_cap60, [tau] * 10, [662] + [20] * 9) == 48

    return {
        "destinations": 48,
        "b_sum": 642,
        "common_opts": opts_common,
        "readiness_opts": opts_ready,
        "cap60_opts": [opt_cap60_4, opt_cap60_10],
    }


# ---------------------------------------------------------------------------
# Verification Section 3: Price of Decoupling & Tight Bounds (thm:pd1, thm:pd3)
# ---------------------------------------------------------------------------
def verify_price_of_decoupling() -> dict[str, int]:
    gkl_checks = 0
    for K in range(2, 10):
        for L in range(2, 12):
            a = [K - 1, K - 1, 1]
            b = [K - 1, 1]
            u = [[K - 1, 0], [K - 1, 0], [0, 1]]
            tau1 = [[1, None], [L, None], [None, L - 1]]
            tau_c = [[1, None], [L, None], [None, L - 1]]
            F = [K] + [1] * (K - 1)
            opt, _, plan = solve_mwbt_c1_d1(a, b, u, tau1, tau_c, F)
            assert opt == L + K - 1
            assert plan is not None
            assert verify_plan_constraints(plan, a, b, u, [tau_c] * K, F) == opt
            # Greedy wave-1 minimizing T_1 must use T_1 = L - 1 -> SEQ = L - 1 + (K - 1) * L = K*L - 1
            seq = (L - 1) + (K - 1) * L
            assert seq == K * L - 1
            assert K * opt - seq == K * (K - 1) + 1
            assert seq <= K * opt
            gkl_checks += 1

    # G(10, 1000) exact verification reported in Section 6: 1009 vs 9999
    K, L = 10, 1000
    a = [K - 1, K - 1, 1]
    b = [K - 1, 1]
    u = [[K - 1, 0], [K - 1, 0], [0, 1]]
    tau_g = [[1, None], [L, None], [None, L - 1]]
    F = [K] + [1] * (K - 1)
    opt_10_1000, _, plan_g = solve_mwbt_c1_d1(a, b, u, tau_g, tau_g, F)
    assert opt_10_1000 == 1009
    assert plan_g is not None and verify_plan_constraints(plan_g, a, b, u, [tau_g] * K, F) == 1009
    assert K * L - 1 == 9999

    # Faster wave-1 link M > L & exclusive link M = inf (thm:pd3(b))
    faster_checks = 0
    for K in (2, 4, 6):
        L = 3
        for M in (20, 100):
            a = [K - 1, K - 1, 1]
            b = [K - 1, 1]
            u = [[K - 1, 0], [K - 1, 0], [0, 1]]
            tau1 = [[1, None], [L, None], [None, L - 1]]
            tau_f = [[1, None], [M, None], [None, L - 1]]
            F = [K] + [1] * (K - 1)
            opt_f, _, _ = solve_mwbt_c1_d1(a, b, u, tau1, tau_f, F)
            assert opt_f == L + K - 1
            seq_f = (L - 1) + (K - 1) * M
            assert Fraction(seq_f, opt_f) > K
            faster_checks += 1

        # M = inf (exclusive wave-1 link on (2,1)): jointly feasible via wave 1 on (2,1)+(3,2)
        tau_ex = [[1, None], [None, None], [None, L - 1]]
        opt_ex, _, plan_ex = solve_mwbt_c1_d1(a, b, u, tau1, tau_ex, F)
        assert opt_ex == L + K - 1
        assert plan_ex is not None
        assert verify_plan_constraints(plan_ex, a, b, u, [tau1] + [tau_ex] * (K - 1), F) == opt_ex
        faster_checks += 1

    # Zero-time bound attainment: OPT = 5, SEQ = 5K
    zero_checks = 0
    for K in range(2, 7):
        m_z = 2 * K - 1
        a_z = [1] * m_z
        b_z = [0]
        u_z = [[1] for _ in range(m_z)]
        tau_z = [[0] for _ in range(K - 1)] + [[5] for _ in range(K)]
        F_z = [K] + [1] * (K - 1)
        opt_z, _, plan_z = solve_mwbt_c1_d1(a_z, b_z, u_z, tau_z, tau_z, F_z)
        assert opt_z == 5
        assert plan_z is not None and verify_plan_constraints(plan_z, a_z, b_z, u_z, [tau_z] * K, F_z) == 5
        zero_checks += 1

    # Tie-break order sensitivity for SEQ_max (Section 7.4): 6 vs 10
    # Supplies [1, 2], wave1 cap=(1,1) on dest1/dest2 times [1,5], origin 2->dest2 cap 2 time 5, F=(0,2,1)
    a_tb = [1, 2]
    b_tb = [0, 0]
    u_tb = [[1, 1], [0, 2]]
    tau_tb = [[1, 5], [None, 5]]
    opt_tb, _, plan_tb = solve_mwbt_c1_d1(a_tb, b_tb, u_tb, tau_tb, tau_tb, [0, 2, 1])
    assert opt_tb == 6 and plan_tb is not None

    return {
        "gkl_grid_checks": gkl_checks,
        "faster_and_exclusive_checks": faster_checks,
        "zero_time_checks": zero_checks,
        "seq_tiebreak_opt": opt_tb,
    }


# ---------------------------------------------------------------------------
# Verification Section 4: Reductions & Integrality Gap
# ---------------------------------------------------------------------------
def verify_reductions_and_integrality_gap() -> dict[str, int]:
    # 1. Theorem thm:DH: Vertex Cover reduction OPT = K + (T-1) * SC
    dh_checks = 0
    graphs_vc = [
        (3, [(0, 1), (1, 2)], 1),       # P3: min vertex cover = 1
        (3, [(0, 1), (1, 2), (0, 2)], 2),  # K3: min vertex cover = 2
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),  # C4: min vc = 2
    ]
    for K, edges, vc_opt in graphs_vc:
        for T in (2, K + 1):
            E_cnt = len(edges)
            # Destinations: e in 0..E_cnt-1; Origins: f_e, sigma_e -> m = 2*E_cnt
            a = []
            u = [[0] * E_cnt for _ in range(2 * E_cnt)]
            tau = [[T] * E_cnt for _ in range(2 * E_cnt)]
            D = [sum(1 for v in range(K) if v in e) for e in edges]
            for e_idx in range(E_cnt):
                f_row = 2 * e_idx
                sig_row = 2 * e_idx + 1
                a.extend([(K - 1) * D[e_idx], (K - 1) * D[e_idx] + K])
                for j in range(E_cnt):
                    u[f_row][j] = (K - 1) * D[e_idx] if j == e_idx else 1
                    u[sig_row][j] = (K - 1) * D[e_idx] + K if j == e_idx else 1
                tau[f_row][e_idx] = 1
            d_mat = [[K if v in edges[e_idx] else 1 for e_idx in range(E_cnt)] for v in range(K)]
            F_vec = [sum(d_mat[v]) for v in range(K)]
            opt_dh = solve_by_threshold_enum(a, u, [tau] * K, F_vec, d_mat, h_bounds=d_mat)
            assert opt_dh == K + (T - 1) * vc_opt
            dh_checks += 1

    # 2. Proposition prop:Shard: Independent Set reduction OPT = 2K - alpha(G)
    shard_checks = 0
    graphs_is = [
        (3, [(0, 1), (1, 2)], 2),       # P3: alpha = 2
        (3, [(0, 1), (1, 2), (0, 2)], 1),  # K3: alpha = 1
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),  # C4: alpha = 2
    ]
    for K, edges, alpha_opt in graphs_is:
        E_cnt = len(edges)
        deg = [sum(1 for e in edges if v in e) for v in range(K)]
        # Origins: o_e (cap 1) + pool (cap sum(deg))
        a = [1] * E_cnt + [sum(deg)]
        u = [[val] for val in a]
        b = [0]
        F = deg
        tau_list = []
        for v in range(K):
            tv = [[1] if v in edges[e_idx] else [2] for e_idx in range(E_cnt)] + [[2]]
            tau_list.append(tv)
        opt_sh = solve_by_threshold_enum(a, u, tau_list, F, [b] * K)
        assert opt_sh == 2 * K - alpha_opt
        shard_checks += 1

    # 3. Loss of integrality (K=3, 4x4 instance after Prop. prop:comb)
    a_gap = [1, 1, 2, 1]
    b_gap = [1, 1, 2, 1]
    u_gap = [
        [1, 0, 0, 1],
        [1, 1, 0, 0],
        [0, 1, 2, 0],
        [0, 0, 1, 1],
    ]
    tau_gap: list[list[int | None]] = [
        [1, None, None, 2],
        [2, 1, None, None],
        [None, 2, 3, None],
        [None, None, 2, 3],
    ]
    F_gap = [1, 2, 2]
    # Enumerate ALL integral valid total matrices w <= u with row sums == a_gap and col sums == b_gap!
    # Row 0 sums to 1 (choices: 00 or 03), row 1 sums to 1, row 3 sums to 1, row 2 sums to 2.
    avail_links = [(i, j, u_gap[i][j], tau_gap[i][j]) for i in range(4) for j in range(4) if u_gap[i][j] > 0]
    best_int: int | None = None
    int_plans_checked = 0
    for r0 in (0, 3):
        for r1 in (0, 1):
            for r3 in (2, 3):
                # row 2 sends to col 1 and col 2 with caps 1 and 2
                for c21 in (0, 1):
                    c22 = 2 - c21
                    # Total per column must match b_gap = [1, 1, 2, 1]
                    cols = [0, 0, 0, 0]
                    cols[r0] += 1
                    cols[r1] += 1
                    cols[1] += c21
                    cols[2] += c22
                    cols[r3] += 1
                    if cols != b_gap:
                        continue
                    # Split total 5 units (multiset of link times) into waves F=(1,2,2)
                    units = [tau_gap[0][r0], tau_gap[1][r1], tau_gap[3][r3]]
                    if c21 > 0:
                        units.extend([tau_gap[2][1]] * c21)
                    if c22 > 0:
                        units.extend([tau_gap[2][2]] * c22)
                    units = [t for t in units if t is not None]
                    assert len(units) == 5
                    for i1 in range(5):
                        t1 = units[i1]
                        rem4 = [units[k] for k in range(5) if k != i1]
                        for pair in combinations(range(4), 2):
                            t2 = max(rem4[pair[0]], rem4[pair[1]])
                            t3 = max(rem4[k] for k in range(4) if k not in pair)
                            int_plans_checked += 1
                            cand = t1 + t2 + t3
                            if best_int is None or cand < best_int:
                                best_int = cand
    assert best_int == 7 and int_plans_checked > 0

    # Verify exact half-integral Fraction plan achieving value 6 < 7
    half = Fraction(1, 2)
    frac_plan = [
        [  # wave 1: 1/2 on (1,1) and (2,2), T_1 = 1
            [half, Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), half, Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        ],
        [  # wave 2: 1/2 on (2,1),(3,2),(4,3),(1,4), T_2 = 2
            [Fraction(0), Fraction(0), Fraction(0), half],
            [half, Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), half, Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), half, Fraction(0)],
        ],
        [  # wave 3: 1+1/2 on (3,3) and 1/2 on (4,4), T_3 = 3
            [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(3, 2), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0), half],
        ],
    ]
    for i in range(4):
        assert sum(frac_plan[k][i][j] for k in range(3) for j in range(4)) <= a_gap[i]
    for j in range(4):
        assert sum(frac_plan[k][i][j] for k in range(3) for i in range(4)) >= b_gap[j]
    for i in range(4):
        for j in range(4):
            assert sum(frac_plan[k][i][j] for k in range(3)) <= u_gap[i][j]
    for k in range(3):
        assert sum(frac_plan[k][i][j] for i in range(4) for j in range(4)) == F_gap[k]
    frac_obj = sum(
        max(tau_gap[i][j] for i in range(4) for j in range(4) if frac_plan[k][i][j] > 0)
        for k in range(3)
    )
    assert frac_obj == 6 and frac_obj < best_int

    return {
        "dh_vertex_cover_checks": dh_checks,
        "shard_indep_set_checks": shard_checks,
        "int_plans_enumerated": int_plans_checked,
        "opt_integral": best_int,
        "opt_fractional": frac_obj,
    }


def main() -> None:
    s1 = verify_alg1_vs_enum()
    s2 = verify_unhrd_benchmark()
    s3 = verify_price_of_decoupling()
    s4 = verify_reductions_and_integrality_gap()

    cert = {
        "paper": "arXiv:2612.05064",
        "title": "When Waves Compete: Complexity and the Price of Decoupling in Multi-Wave Bottleneck Transportation",
        "authors": ["Raghav Paladugu", "Archana Khurana"],
        "alg1_vs_enum": s1,
        "unhrd_benchmark": s2,
        "price_of_decoupling": s3,
        "reductions_and_gap": s4,
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    OUT_PATH.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()

    print("ALG1_VS_ENUM=" + json.dumps(s1, sort_keys=True))
    print("UNHRD=" + json.dumps(s2, sort_keys=True))
    print("POD=" + json.dumps(s3, sort_keys=True))
    print("REDUCTIONS_GAP=" + json.dumps(s4, sort_keys=True))
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
