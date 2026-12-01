#!/usr/bin/env python3
"""
Exact zero-float verifier for Near-Extremal Strong Tournament Atoms (d++(C) = 2m - 2),
Triangle-Spiked Chain Classification, & Exact Enumeration s(m, 2m-2) = (m-2)*2^{m-7}
(arXiv:2611.41216, Salman Ghazal).

Certifies:
  1. Exhaustive vertex-extension generation of ALL near-extremal strong tournament
     atoms (d++(C) = 2m - 2) for m = 5..10, confirming exact counts:
     s(5, 8) = 1, s(6, 10) = 2, s(7, 12) = 5, s(8, 14) = 12, s(9, 16) = 28,
     and extending Ghazal's Table tab:s to s(10, 18) = 64.
  2. Exact 1-to-1 bijection with canonical triangle-spiked chain tournaments
     SpCh_m(P, p) across ALL 112 near-extremal atoms for m = 5..10:
     - Every SpCh_m(P, p) is strong with d++ = 2m - 2 and exact triangle count t_3 = m - 1;
     - Pairwise non-isomorphic across all canonical (P, p);
     - Exact score-sequence stratification into (m - 4) near-upset score classes
       tau_{m, r} (replacing (r, r+1, r+2) in sigma_m by (r+1, r+1, r+1)):
       2^{m-6} atoms for r in {1, m-4} and 2^{m-7} atoms for each 2 <= r <= m-5,
       summing to (m - 2) * 2^{m - 7} for all m >= 6 (1 for m = 5).
  3. Strict separation of d++ from directed-triangle count t_3 at the near-extremal
     level via B_5 (d++=8, t_3=4) vs D_5 (d++=9, t_3=4), both with score (1,2,2,2,3).
  4. Exact verification of Ghazal's recursion / binomial formulas for f(i, n) across
     i = 3..16 using Table tab:s and exact rational Fraction polynomiality check.
"""

import ast
import hashlib
import math
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    fl = fc = bi = 0
    banned = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random", "statistics"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fl += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            fc += 1
        elif isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in banned:
                    bi += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                bi += 1
    return fl, fc, bi


def is_strong(n: int, adj: list[int]) -> bool:
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        m = adj[u] & ~seen
        while m:
            b = m & -m
            v = b.bit_length() - 1
            seen |= b
            stack.append(v)
            m ^= b
    if seen != (1 << n) - 1:
        return False
    rev = [0] * n
    for u in range(n):
        for v in range(n):
            if (adj[u] >> v) & 1:
                rev[v] |= (1 << u)
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        m = rev[u] & ~seen
        while m:
            b = m & -m
            v = b.bit_length() - 1
            seen |= b
            stack.append(v)
            m ^= b
    return seen == (1 << n) - 1


def dpp_val(n: int, adj: list[int]) -> int:
    rev = [0] * n
    for u in range(n):
        for v in range(n):
            if (adj[u] >> v) & 1:
                rev[v] |= (1 << u)
    cnt = 0
    for z in range(n):
        rz = rev[z]
        m = adj[z]
        while m:
            b = m & -m
            x = b.bit_length() - 1
            if adj[x] & rz:
                cnt += 1
            m ^= b
    return cnt


def tri_count(n: int, adj: list[int]) -> int:
    # Exact Moon formula: C(n, 3) - sum_u C(s(u), 2)
    return math.comb(n, 3) - sum(math.comb(adj[u].bit_count(), 2) for u in range(n))


def canon_tournament(n: int, adj: list[int]) -> int:
    scores = [adj[u].bit_count() for u in range(n)]
    sigs = [(scores[u], tuple(sorted(scores[v] for v in range(n) if (adj[u] >> v) & 1))) for u in range(n)]
    for _ in range(2):
        new_sigs = [(sigs[u], tuple(sorted(sigs[v] for v in range(n) if (adj[u] >> v) & 1))) for u in range(n)]
        uniq = sorted(set(new_sigs))
        mp = {x: i for i, x in enumerate(uniq)}
        sigs = [mp[x] for x in new_sigs]
    groups = {}
    for u, sg in enumerate(sigs):
        groups.setdefault(sg, []).append(u)
    ordered_groups = [groups[k] for k in sorted(groups)]
    best = None
    for choice in product(*(permutations(g) for g in ordered_groups)):
        order = [v for grp in choice for v in grp]
        bits = 0
        pos = 0
        for i in range(n):
            ai = adj[order[i]]
            for j in range(i + 1, n):
                if (ai >> order[j]) & 1:
                    bits |= (1 << pos)
                pos += 1
        if best is None or bits < best:
            best = bits
    return best


def build_chain(m: int, P: list[int]) -> list[int]:
    P_sorted = sorted(P)
    rev_arcs = {(P_sorted[i], P_sorted[i - 1]) for i in range(1, len(P_sorted))}
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if (j, i) in rev_arcs:
                adj[j] |= (1 << i)
            else:
                adj[i] |= (1 << j)
    return adj


def build_spch(m: int, p: int, free_sub: tuple[int, ...]) -> list[int]:
    """Build canonical triangle-spiked chain tournament SpCh_m(P, p)."""
    P = {0, p, m - 1} | set(free_sub)
    if p >= 2:
        P.add(1)
    if p <= m - 5:
        P.add(m - 2)
    P_sorted = sorted(P)
    bwd = {(p + 2, p)}
    for i in range(1, len(P_sorted)):
        bwd.add((P_sorted[i], P_sorted[i - 1]))
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if (j, i) in bwd:
                adj[j] |= (1 << i)
            else:
                adj[i] |= (1 << j)
    return adj


def expected_near_upset_score(m: int, r: int) -> tuple[int, ...]:
    """sigma_m with (r, r+1, r+2) replaced by (r+1, r+1, r+1), for r = 1..m-4."""
    sigma = [1, 1] + list(range(2, m - 2)) + [m - 2, m - 2]
    # Remove one copy of r, one of r+1, one of r+2; insert three copies of r+1
    sigma.remove(r)
    sigma.remove(r + 1)
    sigma.remove(r + 2)
    sigma.extend([r + 1, r + 1, r + 1])
    return tuple(sorted(sigma))


def verify_b5_vs_d5() -> str:
    # B_5: backward arcs (4, 0), (4, 1) (0-indexed from Ghazal Fig. 1: 5->1, 5->2)
    # D_5: backward arcs (4, 1), (3, 0) (0-indexed from Ghazal Fig. 1: 5->2, 4->1)
    def from_bwd(n, bwd):
        adj = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if (j, i) in bwd:
                    adj[j] |= (1 << i)
                else:
                    adj[i] |= (1 << j)
        return adj

    b5 = from_bwd(5, {(4, 0), (4, 1)})
    d5 = from_bwd(5, {(4, 1), (3, 0)})
    assert is_strong(5, b5) and is_strong(5, d5)
    sc_b5 = tuple(sorted(b5[u].bit_count() for u in range(5)))
    sc_d5 = tuple(sorted(d5[u].bit_count() for u in range(5)))
    assert sc_b5 == sc_d5 == (1, 2, 2, 2, 3)
    assert tri_count(5, b5) == tri_count(5, d5) == 4
    assert dpp_val(5, b5) == 8 and dpp_val(5, d5) == 9
    assert canon_tournament(5, b5) == canon_tournament(5, build_spch(5, 1, ()))
    return "SEPARATION_B5_D5: score=(1,2,2,2,3) t_3=4 BOTH | d++(B_5)=8 (=SpCh_5) vs d++(D_5)=9"


def verify_ghazal_table_f_polynomials() -> str:
    # Ghazal Table tab:s for c <= 16
    s_table = {
        (3, 3): 1,
        (4, 5): 1,
        (5, 7): 2, (5, 8): 1, (5, 9): 1, (5, 10): 2,
        (6, 9): 4, (6, 10): 2, (6, 11): 5, (6, 12): 8, (6, 13): 7, (6, 14): 6, (6, 15): 3,
        (7, 11): 8, (7, 12): 5, (7, 13): 11, (7, 14): 21, (7, 15): 28, (7, 16): 40,
        (8, 13): 16, (8, 14): 12, (8, 15): 28, (8, 16): 51,
        (9, 15): 32, (9, 16): 28,
    }
    # Verify diagonals s(m, 2m-3) and s(m, 2m-2) in Table tab:s
    for m in range(4, 10):
        assert s_table[(m, 2 * m - 3)] == 2 ** (m - 4)
    for m in range(5, 10):
        exp_near = 1 if m == 5 else (2 if m == 6 else (m - 2) * (1 << (m - 7)))
        assert s_table[(m, 2 * m - 2)] == exp_near

    # Compute f(i, n) via Ghazal Remark cor:rec for i = 0..16, n = 0..24
    NMAX = 24
    f = [[0] * (NMAX + 1) for _ in range(17)]
    f[0][0] = 1
    for n in range(1, NMAX + 1):
        for i in range(17):
            val = f[i][n - 1]
            for (m, c), cnt in s_table.items():
                if m <= n and c <= i:
                    val += cnt * f[i - c][n - m]
            f[i][n] = val

    # Verify Ghazal's exact polynomial formulas from Table tab:f for i = 10..16
    def check_poly(i, n_start, poly_fn):
        for n in range(n_start, NMAX + 1):
            assert Fraction(f[i][n]) == poly_fn(n), f"Poly mismatch at i={i}, n={n}"

    check_poly(10, 6, lambda n: Fraction(5, 2) * n**2 - Fraction(57, 2) * n + 87)
    check_poly(11, 7, lambda n: Fraction(1, 2) * n**3 - 11 * n**2 + Fraction(191, 2) * n - 283)
    check_poly(12, 8, lambda n: Fraction(1, 24) * n**4 - Fraction(19, 12) * n**3 + Fraction(707, 24) * n**2 - Fraction(2771, 12) * n + 638)
    check_poly(13, 8, lambda n: Fraction(3, 2) * n**3 - Fraction(71, 2) * n**2 + 326 * n - 1041)
    check_poly(14, 9, lambda n: Fraction(1, 6) * n**4 - Fraction(13, 2) * n**3 + Fraction(349, 3) * n**2 - 931 * n + 2724)
    check_poly(15, 10, lambda n: Fraction(1, 120) * n**5 - Fraction(1, 2) * n**4 + Fraction(133, 8) * n**3 - 262 * n**2 + Fraction(30013, 15) * n - 5914)
    check_poly(16, 10, lambda n: Fraction(7, 12) * n**4 - Fraction(143, 6) * n**3 + Fraction(5183, 12) * n**2 - Fraction(10751, 3) * n + 11093)

    # Check exact leading degree & coefficient Theorem cor:asym for i = 3,5..16
    for i in range(3, 17):
        if i == 4:
            assert all(f[4][n] == 0 for n in range(1, NMAX + 1))
            continue
        # Finite differences of order D should be constant D! * lambda for n >= floor(2i/3)
        if i % 3 == 0:
            r = i // 3
            D, lead = r, Fraction(1, math.factorial(r))
        elif i % 3 == 2:
            r = (i - 2) // 3
            D, lead = r, Fraction(1, math.factorial(r - 1))
        else:
            r = (i - 1) // 3
            D, lead = r - 1, Fraction(r + 2, 2 * math.factorial(r - 2))
        n0 = (2 * i) // 3
        seq = [Fraction(f[i][n]) for n in range(n0, NMAX + 1)]
        for _ in range(D):
            seq = [seq[k + 1] - seq[k] for k in range(len(seq) - 1)]
        target = lead * math.factorial(D)
        assert all(x == target for x in seq), f"Asymptotic check failed at i={i}"

    return "GHAZAL_TABLE_F_AND_ASYM: i=0..16 exact recursion & polynomials verified n<=24"


def main() -> None:
    self_path = Path(__file__).resolve()
    fl, fc, bi = ast_audit(self_path)
    print(f"AST_AUDIT: float_lits={fl}, float_calls={fc}, bad_imports={bi}")
    assert (fl, fc, bi) == (0, 0, 0)

    summary_lines = []

    # 1. Exhaustive vertex-extension vs SpCh_m(P, p) bijection for m = 5..10
    ext = [build_chain(4, [0, 3])]
    near = []
    for m in range(5, 11):
        # All canonical extremal atoms of order m
        mid = list(range(2, m - 2))
        next_ext = [
            build_chain(m, [0, 1] + list(sub) + [m - 2, m - 1])
            for r in range(len(mid) + 1)
            for sub in combinations(mid, r)
        ]
        assert len(next_ext) == 2 ** (m - 4)

        # Exhaustive vertex extension from ext + near of order m - 1
        exhaust_canons = set()
        next_near = []
        exhaust_scores = {}
        for base in ext + near:
            full = (1 << (m - 1)) - 1
            for mask in range(1, full):
                adj = base[:] + [mask]
                for u in range(m - 1):
                    if not ((mask >> u) & 1):
                        adj[u] |= (1 << (m - 1))
                if not is_strong(m, adj):
                    continue
                if dpp_val(m, adj) == 2 * m - 2:
                    c = canon_tournament(m, adj)
                    if c not in exhaust_canons:
                        exhaust_canons.add(c)
                        next_near.append(adj)
                        sc = tuple(sorted(adj[u].bit_count() for u in range(m)))
                        exhaust_scores[sc] = exhaust_scores.get(sc, 0) + 1
                        assert tri_count(m, adj) == m - 1

        # Independent generation via canonical triangle-spiked chains SpCh_m(P, p)
        spch_canons = set()
        spch_scores = {}
        gen_cnt = 0
        for p in range(1, m - 3):
            v_chain = list(range(0, p + 1)) + list(range(p + 3, m))
            fixed = {0, p, m - 1}
            if p >= 2:
                fixed.add(1)
            if p <= m - 5:
                fixed.add(m - 2)
            free = [v for v in v_chain if v not in fixed]
            for r in range(len(free) + 1):
                for sub in combinations(free, r):
                    adj = build_spch(m, p, sub)
                    assert is_strong(m, adj)
                    assert dpp_val(m, adj) == 2 * m - 2
                    assert tri_count(m, adj) == m - 1
                    c = canon_tournament(m, adj)
                    spch_canons.add(c)
                    sc = tuple(sorted(adj[u].bit_count() for u in range(m)))
                    spch_scores[sc] = spch_scores.get(sc, 0) + 1
                    gen_cnt += 1

        expected = 1 if m == 5 else (2 if m == 6 else (m - 2) * (1 << (m - 7)))
        assert len(exhaust_canons) == expected
        assert gen_cnt == expected and len(spch_canons) == expected
        assert exhaust_canons == spch_canons
        assert exhaust_scores == spch_scores

        # Verify exact score-sequence stratification formula
        if m >= 6:
            exp_sc_map = {}
            for r in range(1, m - 3):
                sc_r = expected_near_upset_score(m, r)
                exp_sc_map[sc_r] = (1 << (m - 6)) if r in (1, m - 4) else (1 << (m - 7))
            assert exhaust_scores == exp_sc_map

        counts_list = [exhaust_scores[k] for k in sorted(exhaust_scores)]
        line = f"m={m:2d}: s(m,2m-3)={len(next_ext):2d} | s(m,2m-2)={expected:2d} (EXACT SpCh bijection, all t_3={m-1}, strata={counts_list})"
        print(line)
        summary_lines.append(line)
        ext, near = next_ext, next_near

    sep_line = verify_b5_vs_d5()
    print(sep_line)
    summary_lines.append(sep_line)

    tab_line = verify_ghazal_table_f_polynomials()
    print(tab_line)
    summary_lines.append(tab_line)

    digest = hashlib.sha256("\n".join(summary_lines).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
