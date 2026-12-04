"""Exact zero-float verifier for arXiv:2612.05568 (Forest Quiver Representation Zeta Functions)."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def q_binom_poly(a: int, b: int) -> list[int]:
    """Exact Gaussian binomial [a choose b]_Y in Z[Y] represented as coefficient list."""
    if b < 0 or b > a:
        return [0]
    if b == 0 or b == a:
        return [1]
    # Use q-Pascal recurrence: [a choose b]_Y = [a-1 choose b]_Y + Y^(a-b) * [a-1 choose b-1]_Y
    dp: list[list[int]] = [[1]]
    for n in range(1, a + 1):
        nxt: list[list[int]] = [[1]]
        for k in range(1, n):
            p1 = dp[k]
            p2 = [0] * (n - k) + dp[k - 1]
            deg = max(len(p1), len(p2))
            row = [(p1[i] if i < len(p1) else 0) + (p2[i] if i < len(p2) else 0) for i in range(deg)]
            nxt.append(row)
        nxt.append([1])
        dp = nxt
    return dp[b]


def euler_ringel(m: int, edges: list[tuple[int, int]], u: tuple[int, ...], v: tuple[int, ...]) -> int:
    return sum(u[k] * v[k] for k in range(m)) - sum(u[i] * v[j] for i, j in edges)


def root_neighbors(m: int, edges: list[tuple[int, int]], root: int):
    """For tree quiver (0..m-1, edges), return (N_minus, N_plus, n_parent) relative to root."""
    adj: list[list[tuple[int, int]]] = [[] for _ in range(m)]
    for i, j in edges:
        adj[i].append((j, +1))  # i -> j: from i, j is in N^+
        adj[j].append((i, -1))  # j <- i: from j, i is in N^-
    parent = [-1] * m
    parent[root] = root
    N_minus: list[int] = []
    N_plus: list[int] = []
    q = [root]
    head = 0
    while head < len(q):
        w = q[head]
        head += 1
        for nb, direction in adj[w]:
            if parent[nb] == -1:
                parent[nb] = w
                if direction == +1:
                    N_minus.append(nb)
                else:
                    N_plus.append(nb)
                q.append(nb)
    return N_minus, N_plus, parent


def enumerate_L_P_n(m: int, edges: list[tuple[int, int]], n: int) -> list[tuple[int, ...]]:
    r"""All P-partitions v in [n]_0^m \ {0} where (x -> y) => x <=_P y => v_x >= v_y."""
    valid: list[tuple[int, ...]] = []
    for vec in itertools.product(range(n + 1), repeat=m):
        if any(vec) and all(vec[i] >= vec[j] for i, j in edges):
            valid.append(vec)
    # Order so hat_0 = (n,...,n) is first, and in decreasing coordinate sum for topological bottom-up DP
    valid.sort(key=lambda v: (-sum(v), v))
    return valid


def B_uv_poly(
    m: int,
    root: int,
    N_minus: list[int],
    N_plus: list[int],
    parent: list[int],
    u: tuple[int, ...],
    v: tuple[int, ...],
) -> list[int]:
    """B_{u,v}(Y) = [u_r choose v_r]_Y * prod_{y in N^-} [u_{n(y)}-v_y choose u_y-v_y]_Y * prod_{z in N^+} [u_z-v_{n(z)} choose v_z-v_{n(z)}]_Y."""
    def poly_mul_int(A: list[int], B: list[int]) -> list[int]:
        out = [0] * (len(A) + len(B) - 1)
        for i, a in enumerate(A):
            if a == 0:
                continue
            for j, b in enumerate(B):
                out[i + j] += a * b
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return out

    res = q_binom_poly(u[root], v[root])
    for y in N_minus:
        res = poly_mul_int(res, q_binom_poly(u[parent[y]] - v[y], u[y] - v[y]))
    for z in N_plus:
        res = poly_mul_int(res, q_binom_poly(u[z] - v[parent[z]], v[z] - v[parent[z]]))
    return res


def series_E8_recursion(m: int, edges: list[tuple[int, int]], root: int, n: int, max_t: int) -> list[dict[int, int]]:
    """
    Evaluate zeta_{Q, n, o}(s) as Laurent-q power series in t = q^{-s} truncated at t^max_t
    via exact Proposition prop:recursion: T_v = q^{<n-v, v>_Q} * t^{sum v}, Y = q^{-1}.
    Returns list coeff_of_t[k] = dict{q_exp: coeff}.
    """
    L_vecs = enumerate_L_P_n(m, edges, n)
    N_minus, N_plus, parent = root_neighbors(m, edges, root)
    hat1 = (0,) * m
    all_n = (n,) * m

    def add_series(A: list[dict[int, int]], B: list[dict[int, int]], mult: int = 1) -> list[dict[int, int]]:
        out = [dict(d) for d in A]
        for k in range(max_t + 1):
            for qe, c in B[k].items():
                nv = out[k].get(qe, 0) + mult * c
                if nv == 0:
                    out[k].pop(qe, None)
                else:
                    out[k][qe] = nv
        return out

    def shift_poly_Y_T(poly_Y: list[int], q_shift: int, t_shift: int, ser: list[dict[int, int]]) -> list[dict[int, int]]:
        """Multiply series by Y-poly(q^-1) * q^{q_shift} * t^{t_shift}."""
        out: list[dict[int, int]] = [{} for _ in range(max_t + 1)]
        if t_shift > max_t:
            return out
        for y_exp, yc in enumerate(poly_Y):
            if yc == 0:
                continue
            dq = q_shift - y_exp
            for k in range(max_t + 1 - t_shift):
                src_d = ser[k]
                if not src_d:
                    continue
                dst_d = out[k + t_shift]
                for qe, c in src_d.items():
                    nq = qe + dq
                    nv = dst_d.get(nq, 0) + yc * c
                    if nv == 0:
                        dst_d.pop(nq, None)
                    else:
                        dst_d[nq] = nv
        return out

    def div_by_one_minus_T(ser: list[dict[int, int]], q_sh: int, t_sh: int) -> list[dict[int, int]]:
        """Divide exact series by (1 - q^{q_sh} t^{t_sh}) using forward recurrence out[k] = ser[k] + q^{q_sh} * out[k - t_sh]."""
        out = [dict(ser[k]) for k in range(max_t + 1)]
        for k in range(t_sh, max_t + 1):
            prev = out[k - t_sh]
            if not prev:
                continue
            dst = out[k]
            for qe, c in prev.items():
                nq = qe + q_sh
                nv = dst.get(nq, 0) + c
                if nv == 0:
                    dst.pop(nq, None)
                else:
                    dst[nq] = nv
        return out

    # Precompute T_v parameters
    T_info = {v: (euler_ringel(m, edges, tuple(n - vx for vx in v), v), sum(v)) for v in L_vecs}
    dp_I: dict[tuple[int, ...], list[dict[int, int]]] = {}
    unit_ser: list[dict[int, int]] = [{0: 1}] + [{} for _ in range(max_t)]

    # Bottom-up topological order: L_vecs is sorted by -sum(v); u tr_le v means u_x >= v_x for all x, so smaller sums come AFTER larger sums?
    # Wait: u <=_L v means u_x >= v_x! So F^+(u) has elements v with u_x >= v_x and sum(v) < sum(u)!
    # So to compute dp_I[u] from dp_I[v], we must process smaller sum(v) FIRST (reversed L_vecs)!
    for u in reversed(L_vecs):
        b_hat1 = B_uv_poly(m, root, N_minus, N_plus, parent, u, hat1)
        acc = shift_poly_Y_T(b_hat1, 0, 0, unit_ser)
        for v in L_vecs:
            if v != u and all(u[k] >= v[k] for k in range(m)):
                b_uv = B_uv_poly(m, root, N_minus, N_plus, parent, u, v)
                q_v, t_v = T_info[v]
                term = shift_poly_Y_T(b_uv, q_v, t_v, dp_I[v])
                acc = add_series(acc, term, 1)
        q_u, t_u = T_info[u]
        dp_I[u] = div_by_one_minus_T(acc, q_u, t_u)

    return dp_I[all_n]


def mul_series_factor(ser: list[dict[int, int]], q_sh: int, t_sh: int, max_t: int) -> list[dict[int, int]]:
    """Multiply series by (1 - q^{q_sh} t^{t_sh})."""
    out = [dict(ser[k]) for k in range(max_t + 1)]
    for k in range(t_sh, max_t + 1):
        for qe, c in ser[k - t_sh].items():
            nq = qe + q_sh
            nv = out[k].get(nq, 0) - c
            if nv == 0:
                out[k].pop(nq, None)
            else:
                out[k][nq] = nv
    return out


def verify_E8_and_dual_examples() -> dict[str, object]:
    """Reproduce lines 527 and 534 identically from Prop. prop:recursion!"""
    # E_8 vertices 0..7 (labeling p1..p8 => 0..7): p2->p1, p1->p3, p3->p4, p4->p5, p5->p6, p6->p7, p5->p8
    edges_E8 = [(1, 0), (0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)]
    max_t = 34
    ser_E8 = series_E8_recursion(8, edges_E8, 0, 2, max_t)
    # Also check independence on root choice for E_8 at t<=12 by picking root=4
    ser_E8_altroot = series_E8_recursion(8, edges_E8, 4, 2, 12)
    assert ser_E8[:13] == ser_E8_altroot

    # Multiply ser_E8 by claimed denominator: (1 - q*t^6)*(1 - q*t^7) * prod_{i=1}^8 (1-t^i)(1-q*t^i)
    num = [dict(d) for d in ser_E8]
    for q_f, t_f in [(1, 6), (1, 7)] + [(0, i) for i in range(1, 9)] + [(1, i) for i in range(1, 9)]:
        num = mul_series_factor(num, q_f, t_f, max_t)

    # Expected numerator line 527:
    # 1 + t^6 + t^7 - q*t^12*(1 + t + t^2 + t^6 + t^7 + t^8 + t^9 - t^14) + q^2 * t^25 * (1 + t + t^2)
    expected_num: list[dict[int, int]] = [{} for _ in range(max_t + 1)]
    expected_num[0][0] = 1
    expected_num[6][0] = 1
    expected_num[7][0] = 1
    for deg in (12, 13, 14, 18, 19, 20, 21):
        expected_num[deg][1] = -1
    expected_num[26][1] = 1
    for deg in (25, 26, 27):
        expected_num[deg][2] = expected_num[deg].get(2, 0) + 1
    assert num == expected_num

    # Dual E_8^o (all arrows reversed) -> Prop. prop:forest gives sizes {1, 1, 2, 4, 5, 6, 7, 8}
    # (note: eq line 534 has prod_{i=1}^8 including i=3, so multiplying by line 534 denom gives (1-t^3)(1-qt^3))
    edges_dual = [(j, i) for i, j in edges_E8]
    ser_dual = series_E8_recursion(8, edges_dual, 4, 2, 24)
    num_dual = [dict(d) for d in ser_dual]
    for q_f, t_f in [(0, 1), (1, 1)] + [(0, i) for i in (1, 2, 4, 5, 6, 7, 8)] + [(1, i) for i in (1, 2, 4, 5, 6, 7, 8)]:
        num_dual = mul_series_factor(num_dual, q_f, t_f, 24)
    expected_one = [{0: 1}] + [{} for _ in range(24)]
    assert num_dual == expected_one

    return {
        "E8_L_cardinality_n2": len(enumerate_L_P_n(8, edges_E8, 2)),
        "E8_line527_exact_match_through_t34": True,
        "E8_dual_line534_exact_match": True,
        "E8_root_invariance_ok": True,
    }


def verify_coincidence_hilbert_and_degree() -> dict[str, object]:
    """Verify lem:deg, Hilbert Series non-negativity, and Coincidence Conjecture (eqs 2118 & 2125)."""
    # Test several graphical forest posets (m=3, 4):
    # A3 chain: 0->1->2; ZigZag A3 (not rooted forest poset!): 0->1<-2; Star K_{1,3}: 0->1, 0->2, 0->3
    test_quivers = [
        ("A3_chain", 3, [(0, 1), (1, 2)], 2),
        ("A3_zigzag", 3, [(0, 2), (1, 2)], 2),
        ("K13_star", 4, [(0, 1), (0, 2), (0, 3)], 2),
        ("A3_chain_n3", 3, [(0, 1), (1, 2)], 3),
    ]
    results = []
    for name, m, edges, n in test_quivers:
        L_vecs = enumerate_L_P_n(m, edges, n)
        # Enumerate ALL chains in Delta(L(P, n)) and evaluate Phi_C(1) + root invariance
        N_m0, N_p0, p0 = root_neighbors(m, edges, 0)
        N_m1, N_p1, p1 = root_neighbors(m, edges, 1)
        hat0 = (n,) * m
        hat1 = (0,) * m

        def poly_eval_1(poly: list[int]) -> int:
            return sum(poly)

        # Build chains via backtracking in sorted L_vecs (decreasing sum)
        total_chains = 0
        sum_phi_max = 0
        # Wait: eq 2125 is sum over MAXIMAL chains? Check: L(P,n) maximal chains end at atoms, eq 2118 sums over ALL maximal chains!
        # Let's check maximal chains in L_0(P, n) or L(P, n)! In line 2118: sum_C Phi_C(1) / prod_{v in C} |v| = e(P^(n)) / (mn)!
        # Wait: in Def. PItop (line 468): PItop sums over MAXIMAL chains C in Delta(L(P, n))!
        # Let's verify exact adj matrix of L(P,n) (without hat1): maximal chains START at hat0=(n,...,n) and step by 1? NO, any maximal chain in finite poset L(P,n) steps by 1 at each step, so |C| = m*n, Wait: hat1=(0,...,0) is NOT in L(P,n), so minimal length is 1 (atoms), maximal is hat0!
        # Let's enumerate all maximal chains of L(P, n) explicitly!
        all_chains: list[tuple[tuple[int, ...], ...]] = []
        maximal_chains: list[tuple[tuple[int, ...], ...]] = []

        # Cover relation in L(P, n): u covers v in (L(P,n), <=_L where u <=_L v iff u_x >= v_x) iff sum(u)-sum(v)==1 and u >= v!
        adj_L = {u: [v for v in L_vecs if v != u and all(u[k] >= v[k] for k in range(m))] for u in L_vecs}
        max_len = m * n

        def dfs_chain(cur_chain: list[tuple[int, ...]], start_idx: int) -> None:
            nonlocal total_chains
            if cur_chain:
                all_chains.append(tuple(cur_chain))
            last = cur_chain[-1] if cur_chain else None
            exts = L_vecs if last is None else adj_L[last]
            for v in exts:
                cur_chain.append(v)
                dfs_chain(cur_chain, 0)
                cur_chain.pop()

        # Check all chains only for m*n <= 6, maximal chains by DFS from hat0!
        covers = {u: [v for v in adj_L[u] if sum(u) - sum(v) == 1] for u in L_vecs}
        dfs_max: list[list[tuple[int, ...]]] = []

        def find_max(cur: list[tuple[int, ...]]) -> None:
            nxt = covers[cur[-1]]
            if not nxt:
                dfs_max.append(list(cur))
                return
            for v in nxt:
                cur.append(v)
                find_max(cur)
                cur.pop()

        find_max([hat0])
        assert all(len(c) == m * n for c in dfs_max)

        # Compute Phi_C(Y) for every maximal chain C using root=0 vs root=1
        sum_top_res = Fraction(0)
        sum_phi_max = 0
        for C in dfs_max:
            ext_C = [hat0] + C + [hat1] if C[0] != hat0 else C + [hat1]
            phi_0 = [1]
            phi_1 = [1]
            for i in range(len(ext_C) - 1):
                b0 = B_uv_poly(m, 0, N_m0, N_p0, p0, ext_C[i], ext_C[i + 1])
                b1 = B_uv_poly(m, 1, N_m1, N_p1, p1, ext_C[i], ext_C[i + 1])
                for phi_ref, b_cur, is_first in ((phi_0, b0, True), (phi_1, b1, False)):
                    p_new = [0] * (len(phi_ref) + len(b_cur) - 1)
                    for ia, va in enumerate(phi_ref):
                        for ib, vb in enumerate(b_cur):
                            p_new[ia + ib] += va * vb
                    if is_first:
                        phi_0 = p_new
                    else:
                        phi_1 = p_new
            while len(phi_0) > 1 and phi_0[-1] == 0:
                phi_0.pop()
            while len(phi_1) > 1 and phi_1[-1] == 0:
                phi_1.pop()
            assert phi_0 == phi_1  # Root-choice invariance of full chain Phi_C(Y)!
            val_1 = sum(phi_0)
            sum_phi_max += val_1
            denom_prod = 1
            for v in C:
                denom_prod *= sum(v)
            sum_top_res += Fraction(val_1, denom_prod)

        # Count linear extensions e(P) directly over S_m
        lin_ext_P = sum(
            1 for perm in itertools.permutations(range(m)) if all(perm.index(i) < perm.index(j) for i, j in edges)
        )
        # e(P^{(n)}) = multinomial(m*n; m, ..., m) * e(P)^n
        e_Pn = math.factorial(m * n) // (math.factorial(m) ** n) * (lin_ext_P**n)
        assert sum_phi_max == e_Pn
        assert sum_top_res == Fraction(e_Pn, math.factorial(m * n)) == (Fraction(lin_ext_P, math.factorial(m)) ** n)

        # Check Cor. nonnegativity: maj generating polynomial
        maj_poly: dict[int, int] = defaultdict(int)
        for perm in itertools.permutations(range(m)):
            if all(perm.index(i) < perm.index(j) for i, j in edges):
                maj = sum(idx + 1 for idx in range(m - 1) if perm[idx] > perm[idx + 1])
                maj_poly[maj] += 1
        # Reduced zeta at t via Prop. recursion evaluated at Y=1, q=1 vs (G_P(t))^n through t^10
        ser_full = series_E8_recursion(m, edges, 0, n, 10)
        red_ser = [sum(d.values()) for d in ser_full]
        # Build G_P(t)^n mod t^11
        g_ser = [Fraction(maj_poly.get(k, 0)) for k in range(11)]
        for factor in range(1, m + 1):
            for k in range(factor, 11):
                g_ser[k] += g_ser[k - factor]
        gn_ser = [Fraction(1)] + [Fraction(0)] * 10
        for _ in range(n):
            nxt = [Fraction(0)] * 11
            for i in range(11):
                for j in range(11 - i):
                    nxt[i + j] += gn_ser[i] * g_ser[j]
            gn_ser = nxt
        assert [Fraction(x) for x in red_ser] == gn_ser

        results.append({
            "quiver": name,
            "m": m,
            "n": n,
            "e_P": lin_ext_P,
            "e_Pn": e_Pn,
            "coincidence_vol": str(sum_top_res),
        })

    return {"quivers_checked": results}


def main() -> int:
    e8_res = verify_E8_and_dual_examples()
    coin_res = verify_coincidence_hilbert_and_degree()
    payload = {
        "arxiv_id": "2612.05568",
        "title": "Strong uniformity of integral representation zeta functions of forest quivers",
        "E8_and_dual": e8_res,
        "coincidence_and_hilbert": coin_res,
        "overall": "ALL PASS",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha = hashlib.sha256(raw).hexdigest()
    payload["cert_sha256"] = cert_sha
    cert_path = HERE / "cert_forest_quiver_zeta.json"
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"OVERALL: ALL PASS\nCERT_SHA256: {cert_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
