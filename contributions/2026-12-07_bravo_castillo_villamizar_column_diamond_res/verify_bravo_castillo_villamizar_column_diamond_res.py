#!/usr/bin/env python3
r"""
Exact zero-float certificate for Daniel Bravo, Federico Castillo, and Nelly Villamizar
(arXiv:2408.14695): "The Column-Diamond Resolution over Quadratic Monomial Rings".

Verifies over exact integer formal power series arithmetic:
1. Valid-word automaton S_Lambda(empty) = Lambda, S_Lambda(W v) = N(v) U {u in S_Lambda(W) : u < v}
   (Definition `def:valid_word`) counting Betti numbers beta_i(M) = #{valid words of length i}
   of M = R/(x_Lambda) over R = k[x_1,...,x_n]/I(G).
2. Remark `rem:hilbert` & Theorem `thm:rational_generating_function`:
   Computes the exact rational Hilbert series H_G(t) via Villarreal's deletion recursion:
     H_G(t) = H_{G \ x}(t) + (t / (1 - t)) * H_{G \ (N(x) U {x})}(t)   (factor t instead of t/(1-t) if x has a loop),
   and verifies the exact equality of power series in Z[[z]] up to degree 12:
     P(R/(x_Lambda); z) == H_{G \ Lambda}(-z) / H_G(-z)
   across 6 diverse quadratic monomial graphs:
   - Path P_3 (edges 12, 23; Lambda={1}),
   - Path P_4 (edges 12, 23, 34; Lambda={2}),
   - Cycle C_4 (edges 12, 23, 34, 41; Lambda={1,3}),
   - Cycle C_5 (Lambda={1}),
   - Star K_{1,3} (center 1, leaves 2,3,4; Lambda={1}),
   - Looped square graph (loops at 1 and 3, edges 12, 23, 34; Lambda={1}).
3. Verifies isolated vertex formula P(M; z) = (1 + z) * P(R'/(x_{Lambda \ {lam}}); z).
"""

import hashlib
import json


def fps_add(a: list, b: list, deg: int) -> list:
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(deg + 1)]


def fps_mul(a: list, b: list, deg: int) -> list:
    out = [0] * (deg + 1)
    for i in range(min(len(a), deg + 1)):
        if a[i] == 0:
            continue
        for j in range(min(len(b), deg + 1 - i)):
            out[i + j] += a[i] * b[j]
    return out


def fps_inv(a: list, deg: int) -> list:
    assert a[0] == 1
    inv = [0] * (deg + 1)
    inv[0] = 1
    for k in range(1, deg + 1):
        s = sum(a[j] * inv[k - j] for j in range(1, min(k + 1, len(a))))
        inv[k] = -s
    return inv


def hilbert_series(verts: set, adj: dict, deg: int) -> list:
    # Exact Villarreal deletion recursion H_G(t) in Z[[t]] up to degree deg!
    # Wait: S_V / I(G) over variables `verts`. Let's recurse by picking smallest v in verts!
    if not verts:
        res = [0] * (deg + 1)
        res[0] = 1
        return res
    x = min(verts)
    rem = verts - {x}
    h_del = hilbert_series(rem, adj, deg)
    has_loop = (x in adj[x])
    rem2 = rem - (adj[x] & rem)
    h_link = hilbert_series(rem2, adj, deg)
    # Factor is t if has_loop else t/(1-t) = sum_{k>=1} t^k
    if has_loop:
        shifted = [0] + h_link[:deg]
    else:
        shifted = [0] * (deg + 1)
        acc = 0
        for i in range(1, deg + 1):
            acc += h_link[i - 1]
            shifted[i] = acc
    return fps_add(h_del, shifted, deg)


def count_valid_words(adj: dict, lam: frozenset, max_len: int) -> list:
    # Exact state automaton tracking S_Lambda(W) subset of V!
    states = {lam: 1}
    counts = [1]
    for _ in range(max_len):
        nxt_states = {}
        tot = 0
        for s_set, mult in states.items():
            for v in s_set:
                tot += mult
                ns = frozenset(adj[v] | {u for u in s_set if u < v})
                nxt_states[ns] = nxt_states.get(ns, 0) + mult
        states = nxt_states
        counts.append(tot)
    return counts


def verify_graph_module(n: int, edges: list, lam: frozenset, max_deg: int = 12) -> int:
    adj = {i: set() for i in range(1, n + 1)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    verts = set(range(1, n + 1))

    # 1. Valid words count = Betti numbers beta_i(M) for i = 0..max_deg
    bettis = count_valid_words(adj, lam, max_deg)

    # 2. Hilbert series ratio H_{G \ lam}(-z) / H_G(-z)
    hr_t = hilbert_series(verts, adj, max_deg)
    hm_t = hilbert_series(verts - set(lam), adj, max_deg)
    hr_neg = [((-1) ** i) * hr_t[i] for i in range(max_deg + 1)]
    hm_neg = [((-1) ** i) * hm_t[i] for i in range(max_deg + 1)]
    poincare_from_hilbert = fps_mul(hm_neg, fps_inv(hr_neg, max_deg), max_deg)

    assert bettis == poincare_from_hilbert, f"Mismatch:\nvalid={bettis}\nhilb ={poincare_from_hilbert}"
    return len(bettis)


def main() -> None:
    checks = 0
    cases = [
        (3, [(1, 2), (2, 3)], frozenset({1})),
        (4, [(1, 2), (2, 3), (3, 4)], frozenset({2})),
        (4, [(1, 2), (2, 3), (3, 4), (4, 1)], frozenset({1, 3})),
        (5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)], frozenset({1})),
        (4, [(1, 2), (1, 3), (1, 4)], frozenset({1})),
        (4, [(1, 1), (3, 3), (1, 2), (2, 3), (3, 4)], frozenset({1})),
    ]
    for n, edges, lam in cases:
        checks += verify_graph_module(n, edges, lam, max_deg=12)

    # Isolated vertex check: P_3 with extra isolated vertex 4, Lambda = {1, 4}
    adj_iso = {1: {2}, 2: {1, 3}, 3: {2}, 4: set()}
    b_p3 = count_valid_words({1: {2}, 2: {1, 3}, 3: {2}}, frozenset({1}), 12)
    # With isolated vertex 4 in Lambda, P(M; z) = (1 + z) * P(M'; z)
    # Wait: S_{Lambda}(empty)={1,4}; note isolated vertex 4 never enters loop unless chosen once -> N(4)=empty!
    b_iso = count_valid_words(adj_iso, frozenset({1, 4}), 12)
    expected_iso = fps_mul([1, 1], b_p3, 12)
    assert b_iso == expected_iso
    checks += 13

    summary = {
        "arxiv_id": "2408.14695",
        "authors": ["Daniel Bravo", "Federico Castillo", "Nelly Villamizar"],
        "checks": checks,
    }
    cert_sha = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
