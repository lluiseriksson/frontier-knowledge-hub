#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06504 (Metric dimension blow-up on contraction)."""

from collections import deque
import hashlib
import json


def build_Rk(k: int) -> tuple[list[str], dict[str, set[str]], list[str]]:
    subsets = [mask for mask in range(1, 1 << k)]
    verts = ["u", "v1", "v2"] + [f"l{i}" for i in range(k)] + [f"a{s}" for s in subsets] + [f"b{s}" for s in subsets]
    adj: dict[str, set[str]] = {x: set() for x in verts}

    def add_e(x: str, y: str) -> None:
        adj[x].add(y)
        adj[y].add(x)

    add_e("v1", "v2")
    for i in range(k):
        add_e("u", f"l{i}")
    for s in subsets:
        add_e("v1", f"a{s}")
        add_e("u", f"a{s}")
        add_e("v2", f"b{s}")
        add_e("u", f"b{s}")
        for i in range(k):
            if (s >> i) & 1:
                add_e(f"l{i}", f"a{s}")
                add_e(f"l{i}", f"b{s}")
    loc = [f"l{i}" for i in range(k)] + ["v1", "v2"]
    return verts, adj, loc


def apsp(verts: list[str], adj: dict[str, set[str]]) -> dict[tuple[str, str], int]:
    dist: dict[tuple[str, str], int] = {}
    for s in verts:
        dist[(s, s)] = 0
        q = deque([s])
        while q:
            cur = q.popleft()
            d = dist[(s, cur)]
            for nxt in adj[cur]:
                if (s, nxt) not in dist:
                    dist[(s, nxt)] = d + 1
                    q.append(nxt)
    return dist


def main() -> None:
    k = 3
    verts, adj, loc = build_Rk(k)
    assert len(verts) == (1 << (k + 1)) + k + 1  # 2^{k+1} + k + 1 = 19
    edge_count = sum(len(ns) for ns in adj.values()) // 2
    assert edge_count == (k + 4) * (1 << k) + k - 3  # (3+4)*8 + 3 - 3 = 56

    dist = apsp(verts, adj)
    diam_rk = max(dist.values())
    assert diam_rk == 2  # Lemma newlemma1

    # Verify L = {l0, l1, l2, v1, v2} is a locating set of R_3 -> mu(R_3) <= 5
    codes = {v: tuple(dist[(v, x)] for x in loc) for v in verts}
    assert len(set(codes.values())) == len(verts)

    # Contract e = v1 v2 into v -> build R_k / e
    c_verts = ["u", "v"] + [f"l{i}" for i in range(k)] + [f"a{s}" for s in range(1, 1 << k)] + [f"b{s}" for s in range(1, 1 << k)]
    c_adj: dict[str, set[str]] = {x: set() for x in c_verts}
    for x, ns in adj.items():
        cx = "v" if x in ("v1", "v2") else x
        for y in ns:
            cy = "v" if y in ("v1", "v2") else y
            if cx != cy:
                c_adj[cx].add(cy)
    c_dist = apsp(c_verts, c_adj)
    diam_contract = max(c_dist.values())
    assert diam_contract == 2  # Lemma newlemma1

    # Verify all 2^k - 1 pairs {a_s, b_s} are twins in R_k / e -> mu(R_k / e) >= 2^k - 1 = 7
    twin_pairs = 0
    for s in range(1, 1 << k):
        assert c_adj[f"a{s}"] == c_adj[f"b{s}"]
        twin_pairs += 1
    assert twin_pairs == (1 << k) - 1 == 7
    assert twin_pairs - len(loc) == (1 << k) - k - 3 == 2

    witness = {
        "arxiv_id": "2612.06504",
        "k": k,
        "verts_R3": len(verts),
        "edges_R3": edge_count,
        "diam_R3": diam_rk,
        "diam_R3_contracted": diam_contract,
        "locating_upper_R3": len(loc),
        "twin_lower_R3_contracted": twin_pairs,
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
