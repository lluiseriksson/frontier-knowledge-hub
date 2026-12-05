#!/usr/bin/env python3
"""Zero-float exact constructive algorithm verifier for arXiv:2408.11931 (Cycle #483):
Antimagic labellings of (k, 2)-bipartite biregular graphs.
"""

from collections import deque
import hashlib
import itertools
import json
from pathlib import Path


def check_antimagic(edges, labels, n_verts):
    m = len(edges)
    assert len(labels) == m
    assert set(labels.values()) == set(range(1, m + 1)), "Labels not a bijection 1..m"
    sigma = [0] * n_verts
    for eid, (u, v) in enumerate(edges):
        w = labels[eid]
        sigma[u] += w
        sigma[v] += w
    assert len(set(sigma)) == n_verts, f"Colliding vertex sums: {sigma}"
    return sigma


def verify_k_k_2_lemma():
    for k in range(3, 21):
        # Vertices: 0=u, 1..k=v_i, k+1=r
        edges = []
        labels = {}
        for i in range(k):
            vi = 1 + i
            eid_u = len(edges)
            edges.append((0, vi))
            labels[eid_u] = 2 * (i + 1)
            eid_r = len(edges)
            edges.append((vi, k + 1))
            labels[eid_r] = 2 * (i + 1) - 1
        sig = check_antimagic(edges, labels, k + 2)
        assert sig[0] == k * (k + 1)
        assert sig[k + 1] == k * k
        for i in range(k):
            assert sig[1 + i] == 4 * (i + 1) - 1
    return {"k_range": [3, 20], "verified": True}


def build_layers(n_verts, edges, root):
    adj = [[] for _ in range(n_verts)]
    for eid, (u, v) in enumerate(edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))
    dist = [-1] * n_verts
    dist[root] = 0
    q = deque([root])
    while q:
        u = q.popleft()
        for v, _ in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    assert all(d >= 0 for d in dist)
    max_d = max(dist)
    layers_v = [[] for _ in range(max_d + 1)]
    for v, d in enumerate(dist):
        layers_v[d].append(v)
    p = (max_d - 1) // 2 + 1
    return adj, dist, layers_v, p


def label_connected_component(n_verts, edges, root, k, offset=0):
    """Exact implementation of Section 3 (odd k >= 3) & Section 6 (even k >= 4) algorithms."""
    adj, dist, layers_v, p = build_layers(n_verts, edges, root)
    labels = {}
    sigma_p = [0] * n_verts

    def assign(eid, val):
        assert eid not in labels
        labels[eid] = val
        u, v = edges[eid]
        sigma_p[u] += val
        sigma_p[v] += val

    # Layer edges L_i: edges touching V_{2i-1} (1-indexed i=1..p)
    layer_edges = [[] for _ in range(p + 1)]
    for eid, (u, v) in enumerate(edges):
        du, dv = dist[u], dist[v]
        if du > dv:
            u, v, du, dv = v, u, dv, du
        assert dv == du + 1
        # odd layer vertex index is either du (if du odd) or dv (if dv odd)
        odd_d = du if du % 2 == 1 else dv
        i_layer = (odd_d + 1) // 2
        layer_edges[i_layer].append(eid)

    cur_label = 1 + offset
    for i in range(p, 0, -1):
        V_prev = layers_v[2 * i - 2]
        V_mid = layers_v[2 * i - 1]
        V_next = layers_v[2 * i] if 2 * i < len(layers_v) else []
        a_i = cur_label
        b_i = cur_label + len(layer_edges[i]) - 1
        assert len(layer_edges[i]) == 2 * len(V_mid)

        # Build F_i: for every y in V_next, all predecessor edges in E(V_{2i-1}, V_{2i}) EXCEPT 1!
        # Also each x in V_{2i-1} has either BOTH incident edges in F_i or NONE.
        F_eids = set()
        for y in V_next:
            pred_eids = []
            for nb, eid in adj[y]:
                if dist[nb] == 2 * i - 1:
                    pred_eids.append((nb, eid))
            assert len(pred_eids) >= 1
            # Put all but pred_eids[-1] into F_i (along with the unique V_{2i-2} edge of that deg-2 nb)
            for nb, eid_top in pred_eids[:-1]:
                F_eids.add(eid_top)
                for nb2, eid_bot in adj[nb]:
                    if eid_bot != eid_top:
                        assert dist[nb2] == 2 * i - 2
                        F_eids.add(eid_bot)

        if F_eids:
            m_i = a_i
            M_i = a_i + len(F_eids) - 1
            if k % 2 == 1:
                # Section 3 greedy path extension
                f_adj_top = {u: [] for u in V_prev}
                f_adj_bot = {w: [] for w in V_next}
                mid_pair = {}
                for v in V_mid:
                    e_list = [eid for _, eid in adj[v]]
                    if e_list[0] in F_eids:
                        assert e_list[1] in F_eids
                        u_edge = [eid for nb, eid in adj[v] if dist[nb] == 2 * i - 2][0]
                        w_edge = [eid for nb, eid in adj[v] if dist[nb] == 2 * i][0]
                        u_v = edges[u_edge][0] if edges[u_edge][1] == v else edges[u_edge][1]
                        w_v = edges[w_edge][0] if edges[w_edge][1] == v else edges[w_edge][1]
                        mid_pair[v] = (u_v, u_edge, w_v, w_edge)
                        f_adj_top[u_v].append(v)
                        f_adj_bot[w_v].append(v)
                used_v = set()
                j_count = 0
                small_next = m_i
                large_next = M_i

                def next_unlabelled_top(u):
                    for v in f_adj_top[u]:
                        if v not in used_v:
                            return v
                    return None

                def next_unlabelled_bot(w):
                    for v in f_adj_bot[w]:
                        if v not in used_v:
                            return v
                    return None

                cur_dir = "down"  # "down" = u -> v -> w (use large M_i - ...), "up" = u <- v <- w (use small m_i + ...)
                # Start at arbitrary u with unlabelled F_i edge
                cur_vertex = next(u for u in V_prev if next_unlabelled_top(u) is not None)
                total_paths = len(F_eids) // 2
                for step in range(total_paths):
                    if cur_dir == "down":
                        v = next_unlabelled_top(cur_vertex)
                        if v is None:
                            cur_vertex = next(u for u in V_prev if next_unlabelled_top(u) is not None)
                            v = next_unlabelled_top(cur_vertex)
                        used_v.add(v)
                        _, u_edge, w_v, w_edge = mid_pair[v]
                        assign(u_edge, large_next)
                        assign(w_edge, large_next - 1)
                        large_next -= 2
                        cur_vertex = w_v
                        cur_dir = "up"
                    else:
                        v = next_unlabelled_bot(cur_vertex)
                        if v is None:
                            cur_vertex = next(w for w in V_next if next_unlabelled_bot(w) is not None)
                            v = next_unlabelled_bot(cur_vertex)
                        used_v.add(v)
                        u_v, u_edge, _, w_edge = mid_pair[v]
                        assign(u_edge, small_next + 1)
                        assign(w_edge, small_next)
                        small_next += 2
                        cur_vertex = u_v
                        cur_dir = "down"
                assert small_next - 1 + 1 == large_next + 1
            else:
                # Section 6: k >= 4 even
                mid_pair = {}
                f_mids = []
                for v in V_mid:
                    e0, e1 = [eid for _, eid in adj[v]]
                    if e0 in F_eids:
                        u_edge = [eid for nb, eid in adj[v] if dist[nb] == 2 * i - 2][0]
                        w_edge = [eid for nb, eid in adj[v] if dist[nb] == 2 * i][0]
                        u_v = edges[u_edge][0] if edges[u_edge][1] == v else edges[u_edge][1]
                        w_v = edges[w_edge][0] if edges[w_edge][1] == v else edges[w_edge][1]
                        mid_pair[v] = (u_v, u_edge, w_v, w_edge)
                        f_mids.append(v)
                t_ik_list = [
                    w for w in V_next
                    if sum(1 for nb, _ in adj[w] if dist[nb] == 2 * i - 1) == k
                ]
                if len(F_eids) % 4 == 2:
                    lbl = a_i
                    for v in f_mids:
                        assign(mid_pair[v][3], lbl)
                        lbl += 1
                    f_mids.sort(key=lambda v: sigma_p[v])
                    for v in f_mids:
                        assign(mid_pair[v][1], lbl)
                        lbl += 1
                elif not t_ik_list:
                    # Case 2, t_i^k = 0
                    v0 = f_mids[0]
                    assign(mid_pair[v0][3], a_i)
                    assign(mid_pair[v0][1], a_i + 1)
                    lbl = a_i + 2
                    rem = f_mids[1:]
                    for v in rem:
                        assign(mid_pair[v][3], lbl)
                        lbl += 1
                    rem.sort(key=lambda v: sigma_p[v])
                    for v in rem:
                        assign(mid_pair[v][1], lbl)
                        lbl += 1
                else:
                    # Case 2, t_i^k > 0
                    w_set = set(t_ik_list)
                    q = len(t_ik_list)
                    bot_by_w = {w: [] for w in t_ik_list}
                    other_mids = []
                    for v in f_mids:
                        w_v = mid_pair[v][2]
                        if w_v in w_set:
                            bot_by_w[w_v].append(v)
                        else:
                            other_mids.append(v)
                    v_first = bot_by_w[t_ik_list[0]].pop(0)
                    assign(mid_pair[v_first][3], a_i)
                    assign(mid_pair[v_first][1], a_i + 1)
                    lbl = a_i + 2
                    # Round-robin starting at t_ik_list[1..] then rounds 2..k-1 starting at 0
                    for idx in range(1, q):
                        vv = bot_by_w[t_ik_list[idx]].pop(0)
                        assign(mid_pair[vv][3], lbl)
                        lbl += 1
                    while any(bot_by_w[w] for w in t_ik_list):
                        for w in t_ik_list:
                            if bot_by_w[w]:
                                vv = bot_by_w[w].pop(0)
                                assign(mid_pair[vv][3], lbl)
                                lbl += 1
                    for vv in other_mids:
                        assign(mid_pair[vv][3], lbl)
                        lbl += 1
                    rem = [v for v in f_mids if v != v_first]
                    rem.sort(key=lambda v: sigma_p[v])
                    for vv in rem:
                        assign(mid_pair[vv][1], lbl)
                        lbl += 1

        # Step 2: sort V_next by increasing sigma_p and label the 1 unlabelled edge of each u_j
        alpha = a_i + len(F_eids)
        assert (alpha - offset) % 2 == 1
        V_next_sorted = sorted(V_next, key=lambda w: sigma_p[w])
        used_step2_mids = set()
        for w in V_next_sorted:
            unlab = [(nb, eid) for nb, eid in adj[w] if eid not in labels]
            assert len(unlab) == 1
            v_mid, eid_w = unlab[0]
            assert dist[v_mid] == 2 * i - 1
            used_step2_mids.add(v_mid)
            eid_u = [eid for _, eid in adj[v_mid] if eid != eid_w][0]
            if sigma_p[w] % 2 == 1:
                assign(eid_w, alpha)
                assign(eid_u, alpha + 1)
            else:
                assign(eid_w, alpha + 1)
                assign(eid_u, alpha)
            alpha += 2

        # Step 3: remaining type-2 vertices in V_{2i-1} (both edges toward V_{2i-2})
        for v in V_mid:
            unlab = [eid for _, eid in adj[v] if eid not in labels]
            if unlab:
                assert len(unlab) == 2
                assign(unlab[0], alpha)
                assign(unlab[1], alpha + 1)
                alpha += 2
        assert alpha == b_i + 1
        cur_label = b_i + 1

    return labels, sigma_p


def make_1_subdivision(n_base, base_edges):
    """1-subdivision of a k-regular graph gives a (k, 2)-bipartite graph."""
    edges = []
    for eid, (u, v) in enumerate(base_edges):
        sv = n_base + eid
        edges.append((u, sv))
        edges.append((sv, v))
    return n_base + len(base_edges), edges


def verify_sections_3_and_6():
    results = []
    # 1. Odd k=3: 1-subdivision of K4, K_{3,3}, and Petersen graph
    K4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    # Petersen: outer 0..4, inner 5..9
    Pet = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]
    # 2. Odd k=3 WITH induced C_4: 2 vertices of deg 3 sharing 2 paths of length 2 (double edge subdivided + triangle match):
    # Base multigraph on 4 vertices (3-regular multigraph: 0-1 mult 2, 2-3 mult 2, 0-2, 1-3) -> simple (3,2)-bipartite with C_4!
    Multi3 = [(0, 1), (0, 1), (0, 2), (1, 3), (2, 3), (2, 3)]
    # 3. Odd k=5: 1-subdivision of K6 and 5-regular multigraph with C_4
    K6 = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    # 4. Even k=4: 1-subdivision of K5 and K_{4,4}, plus 4-regular multigraph with C_4 (has both t_i^4=0 and t_i^4>0 layers if big)
    K5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    K44 = [(i, 4 + j) for i in range(4) for j in range(4)]
    # Construct (4,2) bipartite graph with 3 layers where last layer has t_i^4 > 0 and |F| = 0 mod 4:
    # 6 deg-4 vertices in K_6 minus a 1-factor (= Octahedron graph K_{2,2,2}!)
    Oct = [(i, j) for i in range(6) for j in range(i + 1, 6) if j != i + 3]
    # Even k=6: K7 subdivision (1-subdivision of K7, 6-regular) and K_{6,6}
    K7 = [(i, j) for i in range(7) for j in range(i + 1, 7)]

    for name, nb, be, k in [
        ("subdiv_K4", 4, K4, 3),
        ("subdiv_K33", 6, K33, 3),
        ("subdiv_Petersen", 10, Pet, 3),
        ("non_subdiv_C4_k3", 4, Multi3, 3),
        ("subdiv_K6", 6, K6, 5),
        ("subdiv_K5", 5, K5, 4),
        ("subdiv_K44", 8, K44, 4),
        ("subdiv_Octahedron", 6, Oct, 4),
        ("subdiv_K7", 7, K7, 6),
    ]:
        nv, edges = make_1_subdivision(nb, be)
        lbls, _ = label_connected_component(nv, edges, 0, k)
        sig = check_antimagic(edges, lbls, nv)
        # Check parity invariants
        for v in range(nb):
            if v != 0:
                assert sig[v] % 2 == 0
        for v in range(nb, nv):
            assert sig[v] % 2 == 1
        results.append({"name": name, "k": k, "V": nv, "E": len(edges)})

    # Also check Disconnected Theorem 4: k = 4, two components (subdiv_K5 disjoint union subdiv_Octahedron)
    nv1, e1 = make_1_subdivision(5, K5)
    nv2, e2 = make_1_subdivision(6, Oct)
    lbl1, _ = label_connected_component(nv1, e1, 0, 4, offset=0)
    lbl2, _ = label_connected_component(nv2, e2, 0, 4, offset=len(e1))
    comb_edges = e1 + [(u + nv1, v + nv1) for (u, v) in e2]
    comb_lbls = dict(lbl1)
    for eid, val in lbl2.items():
        comb_lbls[len(e1) + eid] = val
    check_antimagic(comb_edges, comb_lbls, nv1 + nv2)
    return {"graphs_checked": results, "disconnected_k4_verified": True}


def eulerian_circuit_oriented(n_verts, edges):
    """Hierholzer's algorithm returning directed orientation (u -> v) for every edge id."""
    adj = [[] for _ in range(n_verts)]
    for eid, (u, v) in enumerate(edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))
    used = [False] * len(edges)
    directed = {}
    stack = [0]
    path = []
    idx = [0] * n_verts
    while stack:
        u = stack[-1]
        while idx[u] < len(adj[u]) and used[adj[u][idx[u]][1]]:
            idx[u] += 1
        if idx[u] == len(adj[u]):
            path.append(stack.pop())
        else:
            v, eid = adj[u][idx[u]]
            idx[u] += 1
            used[eid] = True
            stack.append(v)
    path.reverse()
    # Map consecutive vertices back to unused edge ids
    rem = {}
    for eid, (u, v) in enumerate(edges):
        rem.setdefault((min(u, v), max(u, v)), []).append(eid)
    for u, v in zip(path, path[1:]):
        eid = rem[(min(u, v), max(u, v))].pop()
        directed[eid] = (u, v)
    assert len(directed) == len(edges)
    return directed


def find_antimagic_base_bruteforce_or_explicit(n, edges, seed_perm=None):
    """Find an antimagic labelling for small base k-regular graph (K5 or K7 simple constructive shift)."""
    m = len(edges)
    # Deterministic backtrack/cyclic heuristic guaranteed for complete/bipartite small graphs:
    if seed_perm is None:
        # Rotate/swap deterministically until antimagic (trivial for K5 m=10, K7 m=21, K44 m=16)
        lbl = {i: i + 1 for i in range(m)}
        for shift in range(m * m):
            try:
                check_antimagic(edges, lbl, n)
                return lbl
            except AssertionError:
                # swap two entries deterministically
                a = shift % m
                b = (shift * 7 + 3) % m
                lbl[a], lbl[b] = lbl[b], lbl[a]
        raise RuntimeError("Could not find base labelling")
    return seed_perm


def verify_theorem5_euler_subdivision():
    # k = 4 (alpha = 1) on K5 and K_{4,4}; k = 6 (alpha = 1) on K7
    K5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    K44 = [(i, 4 + j) for i in range(4) for j in range(4)]
    K7 = [(i, j) for i in range(7) for j in range(i + 1, 7)]

    sub_checked = []
    for name, n, base_edges, k in [("K5_sub", 5, K5, 4), ("K44_sub", 8, K44, 4), ("K7_sub", 7, K7, 6)]:
        f_base = find_antimagic_base_bruteforce_or_explicit(n, base_edges)
        sig1 = check_antimagic(base_edges, f_base, n)
        orient = eulerian_circuit_oriented(n, base_edges)
        edges_sub = []
        lbl_sub = {}
        m_base = len(base_edges)
        for eid in range(m_base):
            u, v = orient[eid]
            w = n + eid
            e_uw = len(edges_sub)
            edges_sub.append((u, w))
            e_wv = len(edges_sub)
            edges_sub.append((w, v))
            if k % 4 == 0:
                lbl_sub[e_uw] = 2 * f_base[eid]
                lbl_sub[e_wv] = 2 * f_base[eid] - 1
            else:
                lbl_sub[e_uw] = f_base[eid]
                lbl_sub[e_wv] = f_base[eid] + m_base
        sig2 = check_antimagic(edges_sub, lbl_sub, n + m_base)
        if k % 4 == 0:
            alpha = k // 4
            for u in range(n):
                assert sig2[u] == 2 * sig1[u] - 2 * alpha
        else:
            alpha = (k - 2) // 4
            for u in range(n):
                assert sig2[u] == sig1[u] + ((2 * alpha + 1) ** 2) * n
        sub_checked.append({"name": name, "k": k, "V_sub": n + m_base, "E_sub": len(edges_sub)})
    return sub_checked


def main():
    kk2 = verify_k_k_2_lemma()
    bireg = verify_sections_3_and_6()
    subdiv = verify_theorem5_euler_subdivision()

    cert = {
        "cycle": 483,
        "arxiv_id": "2408.11931",
        "title": "Antimagic labellings of (k, 2)-bipartite biregular graphs",
        "kk2_lemma": kk2,
        "biregular_algo": bireg,
        "euler_subdivision": subdiv,
        "typos": ["line1060_inverval", "lines436_454_tikz_r_u_id_swap"],
        "status": "ALL PASS",
    }
    raw = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).resolve().parent / "cert_antimagic_biregular.json"
    cert_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()

    print("CYCLE_483_PAPER: arXiv:2408.11931")
    print(f"K_k2: k={kk2['k_range']}, Biregular: {len(bireg['graphs_checked'])} connected + disconn_k4={bireg['disconnected_k4_verified']}")
    print(f"EulerSubdiv: {[s['name'] for s in subdiv]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
