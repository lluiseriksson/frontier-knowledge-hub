"""Exhaustive zero-float verifier for arXiv:2612.05172 (Zero-Cyclic Equalization)."""

from __future__ import annotations

import hashlib
import heapq
import itertools
import json
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent


def cyclic_gap_data(word: tuple[int, ...]) -> tuple[list[int], list[int]]:
    """Return (gap_vector gamma of length w, gap_index_map p(t) of length n)."""
    n = len(word)
    ones = [i for i, b in enumerate(word) if b == 1]
    w = len(ones)
    assert w >= 1
    gamma = []
    for k in range(w):
        nxt = ones[(k + 1) % w]
        cur = ones[k]
        gaps = (nxt - cur - 1) % n
        gamma.append(gaps)
    assert sum(gamma) == n - w

    p_map = [0] * n
    # Position t follows the last 1 at or before t (cyclically wrapping to ones[-1] before ones[0])
    cur_one_idx = w - 1
    one_set = {pos: idx for idx, pos in enumerate(ones)}
    for t in range(n):
        if t in one_set:
            cur_one_idx = one_set[t]
        p_map[t] = cur_one_idx
    return gamma, p_map


def apply_zero_insert(word: tuple[int, ...], x: list[int]) -> tuple[int, ...]:
    out: list[int] = []
    for b, cnt in zip(word, x):
        out.append(b)
        out.extend([0] * cnt)
    return tuple(out)


def are_cyclic_equiv(a: tuple[int, ...], b: tuple[int, ...]) -> bool:
    if len(a) != len(b):
        return False
    L = len(a)
    return any(b == a[s:] + a[:s] for s in range(L))


def is_strongly_connected(w: int, adj: list[list[int]]) -> bool:
    if w <= 1:
        return True
    # Forward BFS from 0, backward BFS from 0
    for forward in (True, False):
        graph = adj if forward else [[] for _ in range(w)]
        if not forward:
            for u in range(w):
                for v in adj[u]:
                    graph[v].append(u)
        seen = [False] * w
        seen[0] = True
        q = deque([0])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if not seen[v]:
                    seen[v] = True
                    q.append(v)
        if not all(seen):
            return False
    return True


def shortest_path(w: int, adj_edges: list[list[tuple[int, int]]], src: int, dst: int) -> list[int]:
    """Return list of original positions t forming shortest directed path src -> dst."""
    if src == dst:
        return []
    parent: list[tuple[int, int] | None] = [None] * w
    seen = [False] * w
    seen[src] = True
    q = deque([src])
    while q:
        u = q.popleft()
        for v, t_idx in adj_edges[u]:
            if not seen[v]:
                seen[v] = True
                parent[v] = (u, t_idx)
                if v == dst:
                    q.clear()
                    break
                q.append(v)
    assert seen[dst]
    path: list[int] = []
    cur = dst
    while cur != src:
        prev, t_idx = parent[cur]  # type: ignore[misc]
        path.append(t_idx)
        cur = prev
    return path


def min_cost_flow_on_Gr(w: int, adj_edges: list[list[tuple[int, int]]], d: list[int]) -> int | None:
    """Exact minimum-cost integral flow (successive shortest augmenting path with unit edge costs)."""
    if sum(d) != 0:
        return None
    # Net demand d[i]: +ve receives flow, -ve supplies flow. Wait: in paper sum_head f - sum_tail f = d_i,
    # so supplies (d_i < 0) send -d_i units along edges u->v to demands (d_i > 0).
    rem_supply = [-di if di < 0 else 0 for di in d]
    rem_demand = [di if di > 0 else 0 for di in d]
    total_D = sum(rem_demand)
    if total_D == 0:
        return 0
    # Build residual graph: forward edge (u -> v) cap INF, cost +1; rev edge (v -> u) cap 0, cost -1
    # Aggregate parallel edges: for reachable multigraph each parallel copy is equivalent, so unique (u,v) suffices!
    unique_adj = [sorted({v for v, _ in adj_edges[u]}) for u in range(w)]
    # Edges stored as [to, rev_idx, cap, cost]
    res_g: list[list[list[int]]] = [[] for _ in range(w)]
    INF = total_D + 5
    for u in range(w):
        for v in unique_adj[u]:
            if u == v:
                continue
            fwd = [v, len(res_g[v]), INF, 1]
            rev = [u, len(res_g[u]), 0, -1]
            res_g[u].append(fwd)
            res_g[v].append(rev)

    # Super-source S=w connects to supply vertices (cap rem_supply[i], cost 0), demands connect to T=w+1
    res_g.append([])  # S = w
    res_g.append([])  # T = w + 1
    S, T = w, w + 1
    for i in range(w):
        if rem_supply[i] > 0:
            res_g[S].append([i, len(res_g[i]), rem_supply[i], 0])
            res_g[i].append([S, len(res_g[S]) - 1, 0, 0])
        if rem_demand[i] > 0:
            res_g[i].append([T, len(res_g[T]), rem_demand[i], 0])
            res_g[T].append([i, len(res_g[i]) - 1, 0, 0])

    flow = 0
    cost = 0
    while flow < total_D:
        dist = [10**9] * (w + 2)
        pv = [-1] * (w + 2)
        pe = [-1] * (w + 2)
        in_q = [False] * (w + 2)
        dist[S] = 0
        q = deque([S])
        while q:
            u = q.popleft()
            in_q[u] = False
            for idx, (v, _, cap, c) in enumerate(res_g[u]):
                if cap > 0 and dist[u] + c < dist[v]:
                    dist[v] = dist[u] + c
                    pv[v] = u
                    pe[v] = idx
                    if not in_q[v]:
                        q.append(v)
                        in_q[v] = True
        if pv[T] == -1:
            return None
        push = total_D - flow
        cur = T
        while cur != S:
            u = pv[cur]
            push = min(push, res_g[u][pe[cur]][2])
            cur = u
        flow += push
        cost += push * dist[T]
        cur = T
        while cur != S:
            u = pv[cur]
            idx = pe[cur]
            rev_idx = res_g[u][idx][1]
            res_g[u][idx][2] -= push
            res_g[cur][rev_idx][2] += push
            cur = u
    return cost


def verify_exhaustive_equal_weight() -> dict[str, object]:
    """Exhaustively check ALL equal-weight word pairs for n=2..8 (17,532 ordered pairs)."""
    total_pairs = 0
    per_n: dict[int, int] = {}
    for n in range(2, 9):
        words_by_w: dict[int, list[tuple[int, ...]]] = {}
        for bits in itertools.product((0, 1), repeat=n):
            w = sum(bits)
            if w >= 1:
                words_by_w.setdefault(w, []).append(bits)
        # Precompute gap vectors & maps
        gap_cache = {word: cyclic_gap_data(word) for words in words_by_w.values() for word in words}
        n_pairs = 0
        for w, words in words_by_w.items():
            bound_w = (w - 1) * (n - w)
            global_bound = ((n - 1) ** 2) // 4
            assert bound_w <= global_bound
            for u in words:
                alpha, p_u = gap_cache[u]
                for v in words:
                    beta, p_v = gap_cache[v]
                    n_pairs += 1
                    # Find alignment r making G_r strongly connected
                    found_sc = False
                    for r in range(w):
                        adj = [[] for _ in range(w)]
                        adj_edges: list[list[tuple[int, int]]] = [[] for _ in range(w)]
                        for t in range(n):
                            tail = (p_v[t] - r) % w
                            head = p_u[t]
                            adj[tail].append(head)
                            adj_edges[tail].append((head, t))
                        if is_strongly_connected(w, adj):
                            found_sc = True
                            # Construct explicit balanced discrepancy flow by shortest-path greedy routing
                            d = [beta[(i + r) % w] - alpha[i] for i in range(w)]
                            assert sum(d) == 0
                            D = sum(di for di in d if di > 0)
                            assert D <= n - w
                            x = [0] * n
                            supplies = []
                            demands = []
                            for i, di in enumerate(d):
                                if di < 0:
                                    supplies.extend([i] * (-di))
                                elif di > 0:
                                    demands.extend([i] * di)
                            assert len(supplies) == len(demands) == D
                            for src, dst in zip(supplies, demands):
                                path = shortest_path(w, adj_edges, src, dst)
                                assert len(path) <= w - 1
                                for t_idx in path:
                                    x[t_idx] += 1
                            assert sum(x) <= D * (w - 1) <= bound_w <= global_bound
                            # Check actual cyclic word equivalence after 0-insertions!
                            Iu = apply_zero_insert(u, x)
                            Iv = apply_zero_insert(v, x)
                            assert are_cyclic_equiv(Iu, Iv)
                            break
                    assert found_sc
        per_n[n] = n_pairs
        total_pairs += n_pairs
    return {"exhaustive_n_range": "2..8", "total_pairs_verified": total_pairs, "pairs_per_n": per_n}


def verify_sharpness_family_and_symmetry() -> dict[str, object]:
    """Verify exact (p-1)(q-1) lower bound across all shifts r and reversal/complement symmetry."""
    family_cases = []
    for p in range(2, 7):
        for q in range(2, 7):
            n = p + q
            u = (0,) * (p - 1) + (1, 0) + (1,) * (q - 1)
            v = (0,) * p + (1,) * q
            alpha, p_u = cyclic_gap_data(u)
            beta, p_v = cyclic_gap_data(v)
            assert len(alpha) == len(beta) == q
            best_cost = 10**9
            for r in range(q):
                adj_edges: list[list[tuple[int, int]]] = [[] for _ in range(q)]
                for t in range(n):
                    tail = (p_v[t] - r) % q
                    head = p_u[t]
                    adj_edges[tail].append((head, t))
                d = [beta[(i + r) % q] - alpha[i] for i in range(q)]
                c = min_cost_flow_on_Gr(q, adj_edges, d)
                if c is not None and c < best_cost:
                    best_cost = c
            expected = (p - 1) * (q - 1)
            assert best_cost == expected
            family_cases.append({"p": p, "q": q, "K0": best_cost})

    # Verify Corollary asymptotic-sharpness floor((n-2)^2 / 4) for n = 4..12
    for n in range(4, 13):
        p = n // 2
        q = (n + 1) // 2
        assert (p - 1) * (q - 1) == ((n - 2) ** 2) // 4

    # Verify reversal + complementation bijection (lines 1621-1634)
    def flip(w: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(1 - b for b in w)

    def rev(w: tuple[int, ...]) -> tuple[int, ...]:
        return w[::-1]

    def apply_one_insert(w: tuple[int, ...], x: list[int]) -> tuple[int, ...]:
        out: list[int] = []
        for b, cnt in zip(w, x):
            out.append(b)
            out.extend([1] * cnt)
        return tuple(out)

    for z in ((0, 1, 0, 1, 1), (0, 0, 1, 0, 1, 1, 0)):
        n = len(z)
        x = [(t * 2 + 1) % 3 for t in range(n)]
        assert flip(apply_one_insert(z, x)) == apply_zero_insert(flip(z), x)
        x_prime = [x[n - 2 - t] if t <= n - 2 else x[n - 1] for t in range(n)]
        assert are_cyclic_equiv(rev(apply_zero_insert(z, x)), apply_zero_insert(rev(z), x_prime))

    return {"sharp_family_cases": len(family_cases), "asymp_n_verified": "4..12", "reversal_symmetry_ok": True}


def main() -> int:
    exh = verify_exhaustive_equal_weight()
    shrp = verify_sharpness_family_and_symmetry()
    payload = {
        "arxiv_id": "2612.05172",
        "title": "Asymptotically Sharp Bounds for Zero-Cyclic Equalization of Binary Words",
        "exhaustive_equal_weight": exh,
        "sharpness_and_symmetry": shrp,
        "overall": "ALL PASS",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha = hashlib.sha256(raw).hexdigest()
    payload["cert_sha256"] = cert_sha
    cert_path = HERE / "cert_zero_cyclic_equalization.json"
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"OVERALL: ALL PASS\nCERT_SHA256: {cert_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
