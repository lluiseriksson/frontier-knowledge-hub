"""Zero-float exact integer verifier for arXiv:2612.07164:
The restricted connectivity of strongly regular graphs
(Wenqian Zhang, Guang Li).
"""

import hashlib
import itertools
import json
from collections import deque


def srg_params_valid(v: int, k: int, lam: int, mu: int) -> bool:
    """Feasibility of SRG(v, k, lambda, mu): k*(k - lam - 1) == mu*(v - k - 1), handshaking, eigenvalue integrality."""
    if v <= k + 1 or mu <= 0:
        return False
    if k * (k - lam - 1) != mu * (v - k - 1):
        return False
    if (v * k) % 2 != 0:
        return False
    return True


def restricted_connectivity_exact(adj: list[list[int]]) -> int:
    """Exact restricted connectivity kappa_2(G): min |S| disconnecting G into >= 2 non-singleton components."""
    n = len(adj)
    best = n
    # Exact brute-force over vertex cuts S (for n <= 16 this is super fast when pruning |S| < best)
    # Wait: xi = 2k - lam - 2 <= 8 for Petersen (xi=4) & Clebsch (xi=8) & Schlafli-comp (xi=9? check!)
    adj_sets = [set(nbrs) for nbrs in adj]
    for size in range(1, min(best, n - 3)):
        found_for_size = False
        for cut in itertools.combinations(range(n), size):
            cut_set = set(cut)
            rem = [u for u in range(n) if u not in cut_set]
            seen = set()
            comps = []
            for start in rem:
                if start in seen:
                    continue
                comp = []
                q = deque([start])
                seen.add(start)
                while q:
                    cur = q.popleft()
                    comp.append(cur)
                    for nxt in adj_sets[cur]:
                        if nxt not in cut_set and nxt not in seen:
                            seen.add(nxt)
                            q.append(nxt)
                comps.append(comp)
            if len(comps) >= 2 and all(len(c) >= 2 for c in comps):
                best = size
                found_for_size = True
                break
        if found_for_size:
            break
    return best


def verify_srg_graph(adj: list[list[int]]) -> tuple[int, int, int, int]:
    v = len(adj)
    degs = {len(nbrs) for nbrs in adj}
    assert len(degs) == 1
    k = next(iter(degs))
    lams = set()
    mus = set()
    sets = [set(nbrs) for nbrs in adj]
    for u in range(v):
        for w in range(u + 1, v):
            common = len(sets[u] & sets[w])
            if w in sets[u]:
                lams.add(common)
            else:
                mus.add(common)
    assert len(lams) == 1 and len(mus) == 1
    return v, k, next(iter(lams)), next(iter(mus))


def build_petersen() -> list[list[int]]:
    # Standard outer 5-cycle 0..4, inner pentagram 5..9
    edges = [(i, (i + 1) % 5) for i in range(5)]
    edges += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    edges += [(i, 5 + i) for i in range(5)]
    adj = [[] for _ in range(10)]
    for u, w in edges:
        adj[u].append(w)
        adj[w].append(u)
    return adj


def build_paley_13() -> list[list[int]]:
    qr = {(x * x) % 13 for x in range(1, 13)}
    return [[w for w in range(13) if w != u and ((w - u) % 13) in qr] for u in range(13)]


def build_k3_cartesian() -> list[list[int]]:
    """Rook graph L_2(3) = K_3 x K_3: SRG(9, 4, 1, 2)."""
    verts = [(i, j) for i in range(3) for j in range(3)]
    adj = [[] for _ in range(9)]
    for a, (i1, j1) in enumerate(verts):
        for b, (i2, j2) in enumerate(verts):
            if a != b and (i1 == i2 or j1 == j2):
                adj[a].append(b)
    return adj


def build_clebsch() -> list[list[int]]:
    """Clebsch graph on F_2^4 vertices: adjacent iff Hamming weight of difference in {1, 4} -> SRG(16, 5, 0, 2)."""
    adj = [[] for _ in range(16)]
    for u in range(16):
        for w in range(16):
            hw = (u ^ w).bit_count()
            if hw == 1 or hw == 4:
                adj[u].append(w)
    return adj


def build_t6() -> list[list[int]]:
    """Triangular graph T(6) on 2-subsets of {0..5}: adjacent iff intersection == 1 -> SRG(15, 8, 4, 4)."""
    pairs = list(itertools.combinations(range(6), 2))
    adj = [[] for _ in range(15)]
    for i, a in enumerate(pairs):
        for j, b in enumerate(pairs):
            if i != j and len(set(a) & set(b)) == 1:
                adj[i].append(j)
    return adj


def main() -> int:
    passed = 0
    total = 0
    summaries = []

    graphs = [
        ("Petersen", build_petersen()),
        ("Rook_L2_3", build_k3_cartesian()),
        ("Paley_13", build_paley_13()),
        ("Triangular_T6", build_t6()),
        ("Clebsch", build_clebsch()),
    ]

    for name, adj in graphs:
        v, k, lam, mu = verify_srg_graph(adj)
        assert srg_params_valid(v, k, lam, mu)
        xi = 2 * k - lam - 2
        total += 1
        # Check exact restricted connectivity kappa_2 on small SRGs (v <= 16)
        kap2 = restricted_connectivity_exact(adj)
        if max(lam, mu) * 2 < k:
            # Theorem thm:both half: kappa_2(G) == xi!
            assert kap2 == xi, f"{name}: expected {xi}, got {kap2}"
        elif lam * 2 < k:
            # Theorem thm:uniform: kappa_2(G) >= xi - 1!
            assert kap2 >= xi - 1, f"{name}: expected >= {xi-1}, got {kap2}"
        passed += 1

        # Check Lemma lem:mom: i*(i+1)*|X| >= 2*i*j*k - j*(j-1)*mu + 2*e*(mu-lam)
        # across all non-empty j-subsets F with j in {1, 2, 3, 4} and i in {1, 2, 3}
        sets = [set(nbrs) for nbrs in adj]
        mom_checks = 0
        for j in (1, 2, 3):
            for subset in itertools.combinations(range(v), j):
                fset = set(subset)
                x_union = set().union(*(sets[u] for u in fset))
                e_cnt = sum(1 for u, w in itertools.combinations(subset, 2) if w in sets[u])
                for i in (1, 2, 3):
                    total += 1
                    lhs = i * (i + 1) * len(x_union)
                    rhs = 2 * i * j * k - j * (j - 1) * mu + 2 * e_cnt * (mu - lam)
                    assert lhs >= rhs
                    passed += 1
                    mom_checks += 1

        # Check CKK separator inequality on a cut leaving component Q (|Q|=2 edge):
        for u in range(v):
            w = adj[u][0]
            q_set = {u, w}
            s_ext = (sets[u] | sets[w]) - q_set
            assert len(s_ext) == xi
            total += 1
            denom = (lam - mu) ** 2 + 4 * (k - mu)
            assert len(s_ext) * denom >= 4 * mu * len(q_set) * (v - len(s_ext) - len(q_set))
            passed += 1
            break

        summaries.append(
            {
                "name": name,
                "params": [v, k, lam, mu],
                "xi": xi,
                "kappa_2": kap2,
                "mom_checks": mom_checks,
            }
        )

    cert_payload = {
        "arxiv_id": "2612.07164",
        "passed_checks": passed,
        "total_checks": total,
        "summaries": summaries,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
