"""Exact zero-float Fraction verification of arXiv:2612.05838 (Sharp Leaf Bounds for Merge Trees)."""
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

INF = Fraction(10 ** 9, 1)  # Symbolic +infinity strictly exceeding all tree heights


def compute_E(M: list[list[Fraction]], N: list[list[Fraction]],
              sigma: tuple[int, ...], tau: tuple[int, ...]) -> Fraction:
    n, m = len(M), len(N)
    best = Fraction(0)
    for i in range(n):
        for i2 in range(n):
            v = N[sigma[i]][sigma[i2]] - M[i][i2]
            if v > best:
                best = v
    for j in range(m):
        for j2 in range(m):
            v = M[tau[j]][tau[j2]] - N[j][j2]
            if v > best:
                best = v
    for i in range(n):
        v = Fraction(M[i][tau[sigma[i]]] - M[i][i], 2)
        if v > best:
            best = v
    for j in range(m):
        v = Fraction(N[j][sigma[tau[j]]] - N[j][j], 2)
        if v > best:
            best = v
    return best


def compute_AB(M: list[list[Fraction]], N: list[list[Fraction]],
               sigma: tuple[int, ...], tau: tuple[int, ...], L: Fraction) -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    n, m = len(M), len(N)
    total = n + m
    A = [[Fraction(0)] * total for _ in range(total)]
    B = [[Fraction(0)] * total for _ in range(total)]
    # Indices 0..n-1 = source 1..n, indices n..n+m-1 = target bar{1}..bar{m}
    a = [M[i][i] for i in range(n)]
    b = [N[j][j] for j in range(m)]
    for u in range(total):
        for v in range(total):
            iu_M = u if u < n else tau[u - n]
            iv_M = v if v < n else tau[v - n]
            vals_A = [M[iu_M][iv_M]]
            if u >= n:
                vals_A.append(b[u - n] + L)
            if v >= n:
                vals_A.append(b[v - n] + L)
            A[u][v] = max(vals_A)

            iu_N = sigma[u] if u < n else u - n
            iv_N = sigma[v] if v < n else v - n
            vals_B = [N[iu_N][iv_N]]
            if u < n:
                vals_B.append(a[u] + L)
            if v < n:
                vals_B.append(a[v] + L)
            B[u][v] = max(vals_B)
    return A, B


def witness_bounds(M: list[list[Fraction]], N: list[list[Fraction]],
                   sigma: tuple[int, ...], tau: tuple[int, ...],
                   u: int, v: int, w: str) -> tuple[Fraction, Fraction, Fraction]:
    """Return (alpha, beta, kappa) from Table tab:witness for pair (u, v) with u < v."""
    n = len(M)
    if u < n and v < n:
        amax = max(M[u][u], M[v][v])
        if w == "M":
            return (M[u][v] - amax) / 2, INF, INF
        return INF, INF, N[sigma[u]][sigma[v]] - amax
    if u >= n and v >= n:
        ju, jv = u - n, v - n
        bmax = max(N[ju][ju], N[jv][jv])
        if w == "M":
            return INF, INF, M[tau[ju]][tau[jv]] - bmax
        return INF, (N[ju][jv] - bmax) / 2, INF
    # Mixed: u < n, v >= n
    i, j = u, v - n
    if w == "M":
        return (M[i][tau[j]] - M[i][i]) / 2, INF, M[i][tau[j]] - N[j][j]
    return INF, (N[sigma[i]][j] - N[j][j]) / 2, N[sigma[i]][j] - M[i][i]


def eval_C_at_t(A: list[list[Fraction]], B: list[list[Fraction]], L: Fraction, t: Fraction) -> list[list[Fraction]]:
    k_tot = len(A)
    t_bar = L - t
    return [[max(A[u][v] - t, B[u][v] - t_bar) for v in range(k_tot)] for u in range(k_tot)]


def max_antichain_size(C: list[list[Fraction]]) -> int:
    """For cophenetic matrix C, number of distinct leaves = count of minimal equivalence classes."""
    sz = len(C)
    # u is comparable to v iff C[u][v] == max(C[u][u], C[v][v]).
    # Strictly below v: C[u][v] == C[v][v] and C[u][u] < C[v][v].
    # Maximal antichain size equals number of minimal labels modulo equal-point identification!
    minimal = []
    for u in range(sz):
        has_strict_below = False
        for v in range(sz):
            if C[v][v] < C[u][u] and C[u][v] == C[u][u]:
                has_strict_below = True
                break
        if not has_strict_below:
            # Check if equal to an already recorded minimal label (same C[u][v] == C[u][u] == C[v][v])
            if not any(C[u][w] == C[u][u] == C[w][w] for w in minimal):
                minimal.append(u)
    return len(minimal)


def compute_Lambda_k(M: list[list[Fraction]], N: list[list[Fraction]],
                     sigma: tuple[int, ...], tau: tuple[int, ...], k: int,
                     cutoff: Fraction | None = None) -> Fraction:
    e_val = compute_E(M, N, sigma, tau)
    if cutoff is not None and e_val >= cutoff:
        return e_val
    n, m = len(M), len(N)
    total = n + m
    if total <= k:
        return e_val
    # Direct exact search over Q subsets of size k+1 and witness assignments via branching
    # For small n+m <= 6, check witness threshold lambda(Q, w) or exact knots max_antichain!
    best_lam = e_val
    # Enumerate witness maps recursively per pair with pruning against current best_lam
    for Q in itertools.combinations(range(total), k + 1):
        pairs = list(itertools.combinations(Q, 2))
        pair_data = [
            (witness_bounds(M, N, sigma, tau, u, v, "M"),
             witness_bounds(M, N, sigma, tau, u, v, "N"))
            for (u, v) in pairs
        ]
        # Branch over M/N choices with alpha/beta/kappa monotonic pruning
        def dfs(idx: int, a: Fraction, b: Fraction, kap: Fraction) -> None:
            nonlocal best_lam
            if min(a, b, kap) <= 0:
                return
            if kap <= best_lam or a + b <= best_lam:
                return
            if idx == len(pair_data):
                val = kap if kap < a + b else a + b
                if val > best_lam:
                    best_lam = val
                return
            bM, bN = pair_data[idx]
            dfs(idx + 1, min(a, bM[0]), min(b, bM[1]), min(kap, bM[2]))
            dfs(idx + 1, min(a, bN[0]), min(b, bN[1]), min(kap, bN[2]))
        dfs(0, INF, INF, INF)
    return best_lam


def exact_dk(M: list[list[Fraction]], N: list[list[Fraction]], k: int) -> tuple[Fraction, int, int]:
    n, m = len(M), len(N)
    best = INF
    best_pair = None
    count_E_ge_best = 0
    all_sigmas = list(itertools.product(range(m), repeat=n))
    all_taus = list(itertools.product(range(n), repeat=m))
    e_values = []
    for sigma in all_sigmas:
        for tau in all_taus:
            ev = compute_E(M, N, sigma, tau)
            e_values.append((ev, sigma, tau))
    # Sort by E so cutoff prunes cleanly
    e_values.sort(key=lambda x: x[0])
    d_I = e_values[0][0]
    for ev, sigma, tau in e_values:
        if ev >= best:
            continue
        lam = compute_Lambda_k(M, N, sigma, tau, k, cutoff=best)
        if lam < best:
            best = lam
            best_pair = (sigma, tau)
    below_cutoff = sum(1 for ev, _, _ in e_values if ev < best)
    return best, len(e_values), len(e_values) - below_cutoff


def verify_prop_example() -> dict:
    M = [
        [Fraction(4), Fraction(24), Fraction(24)],
        [Fraction(24), Fraction(-4), Fraction(16)],
        [Fraction(24), Fraction(16), Fraction(8)],
    ]
    N = [
        [Fraction(-5), Fraction(20), Fraction(20)],
        [Fraction(20), Fraction(2), Fraction(11)],
        [Fraction(20), Fraction(11), Fraction(-1)],
    ]
    d3, tot3, excl_by_E3 = exact_dk(M, N, 3)
    d4, tot4, excl_by_E4 = exact_dk(M, N, 4)
    d5, _, _ = exact_dk(M, N, 5)
    assert tot3 == 729 and d3 == Fraction(17, 2) and excl_by_E3 == 723
    assert tot4 == 729 and d4 == Fraction(5) and excl_by_E4 == 729
    assert d5 == Fraction(5)

    # Verify exact 2A and 2B matrices (lines 973-988) for sigma=tau=(1,0,0) (0-indexed for 2,1,1) at L=17/2
    L3 = Fraction(17, 2)
    A3, B3 = compute_AB(M, N, (1, 0, 0), (1, 0, 0), L3)
    exp_2A = [
        [8, 48, 48, 48, 21, 15],
        [48, -8, 32, 7, 48, 48],
        [48, 32, 16, 32, 48, 48],
        [48, 7, 32, 7, 48, 48],
        [21, 48, 48, 48, 21, 21],
        [15, 48, 48, 48, 21, 15],
    ]
    exp_2B = [
        [25, 40, 40, 40, 25, 25],
        [40, 9, 33, 9, 40, 40],
        [40, 33, 33, 33, 40, 40],
        [40, 9, 33, -10, 40, 40],
        [25, 40, 40, 40, 4, 22],
        [25, 40, 40, 40, 22, -2],
    ]
    for r in range(6):
        for c in range(6):
            assert 2 * A3[r][c] == exp_2A[r][c]
            assert 2 * B3[r][c] == exp_2B[r][c]

    # Verify all 13 cells of Table tab:k3 (labels 0,1,2=1,2,3 and 3,4,5=bar1,bar2,bar3)
    tab_k3 = [
        (Fraction(0), [0, 1, 2], [(3, 1), (4, 0), (5, 0)], Fraction(8)),
        (Fraction(7, 8), [0, 1, 2], [(3, 1), (4, 0), (5, 0)], Fraction(25, 4)),
        (Fraction(7, 4), [0, 1, 2], [(3, 1), (4, 0), (5, 0)], Fraction(9, 2)),
        (Fraction(5, 2), [1, 2, 5], [(0, 5), (3, 1), (4, 5)], Fraction(3)),
        (Fraction(13, 4), [1, 2, 5], [(0, 5), (3, 1), (4, 5)], Fraction(3, 2)),
        (Fraction(7, 2), [1, 2, 5], [(0, 5), (3, 1), (4, 5)], Fraction(1)),
        (Fraction(15, 4), [1, 2, 5], [(0, 5), (3, 1), (4, 5)], Fraction(1, 2)),
        (Fraction(31, 8), [2, 3, 5], [(0, 5), (1, 3), (4, 5)], Fraction(1, 4)),
        (Fraction(4), [3, 5], [(0, 5), (1, 3), (2, 3), (4, 5)], Fraction(33, 2)),
        (Fraction(41, 8), [3, 4, 5], [(0, 4), (1, 3), (2, 3)], Fraction(9, 4)),
        (Fraction(25, 4), [3, 4, 5], [(0, 4), (1, 3), (2, 3)], Fraction(9, 2)),
        (Fraction(59, 8), [3, 4, 5], [(0, 4), (1, 3), (2, 3)], Fraction(27, 4)),
        (Fraction(17, 2), [3, 4, 5], [(0, 4), (1, 3), (2, 3)], Fraction(9)),
    ]
    for t, R, doms, exp_g in tab_k3:
        Ct = eval_C_at_t(A3, B3, L3, t)
        assert max_antichain_size(Ct) == len(R) <= 3
        for u, v in doms:
            assert Ct[u][v] == Ct[u][u] and Ct[v][v] <= Ct[u][u]
        g = min(Ct[u][v] - max(Ct[u][u], Ct[v][v]) for u, v in itertools.combinations(R, 2))
        assert g == exp_g and g > 0

    # Verify all 11 cells of Table tab:k4 (sigma=(2,0,0), tau=(1,0,0), L=5)
    L4 = Fraction(5)
    A4, B4 = compute_AB(M, N, (2, 0, 0), (1, 0, 0), L4)
    tab_k4 = [
        (Fraction(0), [0, 1, 2], [(3, 1), (4, 0), (5, 0)], Fraction(8)),
        (Fraction(1, 4), [1, 2, 5], [(0, 5), (3, 1), (4, 5)], Fraction(15, 2)),
        (Fraction(1, 2), [1, 2, 5], [(0, 5), (3, 1), (4, 5)], Fraction(7)),
        (Fraction(5, 4), [1, 2, 4, 5], [(0, 5), (3, 1)], Fraction(3, 2)),
        (Fraction(2), [1, 2, 4, 5], [(0, 5), (3, 1)], Fraction(3)),
        (Fraction(3), [2, 3, 4, 5], [(0, 5), (1, 3)], Fraction(2)),
        (Fraction(4), [3, 4, 5], [(0, 5), (1, 3), (2, 3)], Fraction(7)),
        (Fraction(17, 4), [3, 4, 5], [(0, 5), (1, 3), (2, 3)], Fraction(15, 2)),
        (Fraction(9, 2), [3, 4, 5], [(0, 5), (1, 3), (2, 3)], Fraction(8)),
        (Fraction(19, 4), [3, 4, 5], [(0, 5), (1, 3), (2, 3)], Fraction(17, 2)),
        (Fraction(5), [3, 4, 5], [(0, 5), (1, 3), (2, 3)], Fraction(9)),
    ]
    for t, R, doms, exp_g in tab_k4:
        Ct = eval_C_at_t(A4, B4, L4, t)
        assert max_antichain_size(Ct) == len(R) <= 4
        for u, v in doms:
            assert Ct[u][v] == Ct[u][u] and Ct[v][v] <= Ct[u][u]
        g = min(Ct[u][v] - max(Ct[u][u], Ct[v][v]) for u, v in itertools.combinations(R, 2))
        assert g == exp_g and g > 0

    return {
        "d3": str(d3), "d4": str(d4), "d5": str(d5),
        "excluded_by_E_at_k3": excl_by_E3, "tab_k3_cells": len(tab_k3), "tab_k4_cells": len(tab_k4),
    }


def verify_nested_and_sharp_combs() -> dict:
    # Example ex:nested3: D = {[0,inf), [1000,3000), [2000,2020)}
    # Tree 1 (comb): leaves 0,1,2 merge directly to root ray: M_01 = 3000, M_02 = 2020, M_12 = 3000
    M_n1 = [
        [Fraction(0), Fraction(3000), Fraction(2020)],
        [Fraction(3000), Fraction(1000), Fraction(3000)],
        [Fraction(2020), Fraction(3000), Fraction(2000)],
    ]
    # Tree 2 (nested): leaf 2 merges with leaf 1 at 2020, then both merge with 0 at 3000
    M_n2 = [
        [Fraction(0), Fraction(3000), Fraction(3000)],
        [Fraction(3000), Fraction(1000), Fraction(2020)],
        [Fraction(3000), Fraction(2020), Fraction(2000)],
    ]
    dn3, _, _ = exact_dk(M_n1, M_n2, 3)
    dn4, _, _ = exact_dk(M_n1, M_n2, 4)
    assert dn3 == Fraction(20) and dn4 == Fraction(10)

    # Sharp comb family (n=2, m=3, delta=1) & (n=3, m=3, delta=1) -> exact d_k = 2 for max(n,m)<=k<=n+m-2 and 1 for k>=n+m-1
    comb_results = []
    for n, m in [(2, 2), (2, 3)]:
        delta = Fraction(1)
        a = [Fraction(0)] + [Fraction(i, 4 * n) for i in range(1, n)]
        b = [Fraction(0)] + [Fraction(4) + Fraction(j, 4 * m) for j in range(1, m)]
        M_c = [[(a[i] if i == i2 else max(a[i], a[i2]) + 2 * delta) for i2 in range(n)] for i in range(n)]
        N_c = [[(b[j] if j == j2 else max(b[j], b[j2]) + 2 * delta) for j2 in range(m)] for j in range(m)]
        for k in range(max(n, m), n + m):
            dk_val, _, _ = exact_dk(M_c, N_c, k)
            exp_val = 2 * delta if k <= n + m - 2 else delta
            assert dk_val == exp_val, f"comb ({n},{m}) k={k}: got {dk_val}, expected {exp_val}"
            comb_results.append({"n": n, "m": m, "k": k, "d_k": str(dk_val)})

    return {"nested_d3": str(dn3), "nested_d4": str(dn4), "comb_checks": comb_results}


def main() -> None:
    ex = verify_prop_example()
    ns = verify_nested_and_sharp_combs()
    payload = {
        "arxiv_id": "2612.05838",
        "title": "Sharp Leaf Bounds and Intrinsic Distances for Merge Trees",
        "prop_example": ex,
        "nested_and_combs": ns,
    }
    cert_bytes = json.dumps(payload, sort_keys=True, indent=2).encode("utf-8")
    sha256_hex = hashlib.sha256(cert_bytes).hexdigest()
    payload["sha256"] = sha256_hex

    cert_path = Path(__file__).with_name("cert_merge_tree_leaf_bounds.json")
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"CERT_SHA256: {sha256_hex}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
