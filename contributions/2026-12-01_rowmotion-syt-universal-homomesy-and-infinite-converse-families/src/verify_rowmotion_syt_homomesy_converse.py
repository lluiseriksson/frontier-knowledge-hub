#!/usr/bin/env python3
"""Exact zero-float verifier for Elizalde-Striker SYT Rowmotion via Chutes & Ladders
(arXiv:2611.41758v1):
  1. Universal semidistributive path-indicator & (asc - hdes) 0-homomesy,
     core-stripping invariance, and self-conjugate/rectangle homomesy atlas
     including (3,2,1), (3,3,3), (3,3,2), (4,2,1,1), (4,4,4), (4,3,2,1).
  2. Exact closed-form & parity-dichotomy theorem for infinite non-distributive
     family C_n = C_1 + C_{n-2} + C_1 (n >= 3): matches promotion iff n is even.
  3. Exact closed-form & first-return single-cycle theorem for infinite
     non-distributive family H_n = Hook(2, 1^{n-3}) + C_1 (n >= 4): single cycle
     of length n(n-2) matching promotion for ALL n >= 4.
  4. Exhaustive converse-of-Corollary-6 atlas for all non-distributive skew shapes
     n = 3..6, zero non-distributive straight-shape matches for n <= 10 (|SYT|<=900),
     and connected non-distributive family K_k = (k+2,2,2)/(1,1,0) matching promotion
     for k = 1..6 (n = 5..10).

Pure Python stdlib (int, fractions.Fraction, math, ast, hashlib, collections).
AST-audited: 0 float literals, 0 float() calls, 0 ast.Div operators.
"""

import ast
import hashlib
import math
import pathlib
from collections import Counter
from fractions import Fraction


def ast_audit_zero_float(filepath: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    n_float_lit = 0
    n_float_call = 0
    n_div = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_float_lit += 1
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "float"
        ):
            n_float_call += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            n_div += 1
    assert (n_float_lit, n_float_call, n_div) == (0, 0, 0), (
        f"AST_AUDIT FAILED: {n_float_lit}/{n_float_call}/{n_div}"
    )
    return (n_float_lit, n_float_call, n_div)


def syt_of_skew(cells: list[tuple[int, int]]) -> list[tuple[int, ...]]:
    cells = sorted(cells)
    cell_set = set(cells)
    n = len(cells)
    res: list[tuple[int, ...]] = []
    placed: dict[tuple[int, int], int] = {}

    def bt(k: int) -> None:
        if k > n:
            res.append(tuple(placed[c] for c in cells))
            return
        for c in cells:
            if c not in placed:
                r, col = c
                if ((r - 1, col) not in cell_set or (r - 1, col) in placed) and (
                    (r, col - 1) not in cell_set or (r, col - 1) in placed
                ):
                    placed[c] = k
                    bt(k + 1)
                    del placed[c]

    bt(1)
    return res


def is_distributive(cells: list[tuple[int, int]]) -> bool:
    """Theorem thm:dist / Lemma lem:3rows-cols: non-distributive iff 3 cells NE-chain."""
    for r1, c1 in cells:
        for r2, c2 in cells:
            if r1 < r2 and c1 > c2:
                for r3, c3 in cells:
                    if r2 < r3 and c2 > c3:
                        return False
    return True


def compute_rowmotion_and_promotion(cells: list[tuple[int, int]]):
    cells = sorted(cells)
    n = len(cells)
    syts = syt_of_skew(cells)
    m = len(syts)
    idx_of = {t: i for i, t in enumerate(syts)}
    up_covers: list[list[int]] = [[] for _ in range(m)]
    dn_covers: list[list[int]] = [[] for _ in range(m)]
    asc_cnt = [0] * m
    hdes_cnt = [0] * m
    des_cnt = [0] * m
    maj_val = [0] * m
    inv_val = [0] * m

    for u_idx, t in enumerate(syts):
        pos = [(-1, -1, -1)] * (n + 1)
        pi = [0] * n
        for ci, val in enumerate(t):
            pos[val] = (cells[ci][0], cells[ci][1], ci)
            pi[val - 1] = ci
        inv_val[u_idx] = sum(
            1 for a in range(n) for b in range(a + 1, n) if pi[a] > pi[b]
        )
        for v in range(1, n):
            r1, c1, ci1 = pos[v]
            r2, c2, ci2 = pos[v + 1]
            if r1 < r2 and c1 > c2:
                hdes_cnt[u_idx] += 1
                tl = list(t)
                tl[ci1], tl[ci2] = v + 1, v
                v_idx = idx_of[tuple(tl)]
                up_covers[u_idx].append(v_idx)
                dn_covers[v_idx].append(u_idx)
            if r1 > r2 and c1 < c2:
                asc_cnt[u_idx] += 1
            if r2 > r1:
                des_cnt[u_idx] += 1
                maj_val[u_idx] += v

    order = sorted(range(m), key=lambda i: inv_val[i])
    le = [0] * m
    for x in order:
        mask = 1 << x
        for y in dn_covers[x]:
            mask |= le[y]
        le[x] = mask

    up_sets: list[set[int]] = [set() for _ in range(m)]
    dn_sets: list[set[int]] = [set() for _ in range(m)]
    for x in range(m):
        for y in up_covers[x]:
            diff = le[y] & (~le[x])
            for z in order:
                if (diff >> z) & 1:
                    up_sets[x].add(z)
                    dn_sets[y].add(z)
                    break

    up_map = {frozenset(up_sets[x]): x for x in range(m)}
    assert len(up_map) == m
    rho = [up_map[frozenset(dn_sets[x])] for x in range(m)]

    # Verify fundamental semidistributive identity: up_sets[rho[x]] == dn_sets[x]
    for x in range(m):
        assert up_sets[rho[x]] == dn_sets[x]
        assert len(dn_sets[x]) == asc_cnt[x]
        assert len(up_sets[x]) == hdes_cnt[x]

    # Schutzenberger promotion
    prom: list[int] = []
    for t in syts:
        grid = {cells[i]: t[i] for i in range(n)}
        cur = next(c for c, v in grid.items() if v == 1)
        while True:
            r, c = cur
            cand = []
            if (r + 1, c) in grid:
                cand.append((grid[(r + 1, c)], (r + 1, c)))
            if (r, c + 1) in grid:
                cand.append((grid[(r, c + 1)], (r, c + 1)))
            if not cand:
                break
            _, nxt = min(cand)
            grid[cur] = grid[nxt]
            cur = nxt
        for k in grid:
            grid[k] -= 1
        grid[cur] = n
        prom.append(idx_of[tuple(grid[c] for c in cells)])

    def get_orbits(perm: list[int]) -> list[list[int]]:
        seen = [False] * m
        out: list[list[int]] = []
        for i in range(m):
            if not seen[i]:
                o = []
                cur = i
                while not seen[cur]:
                    seen[cur] = True
                    o.append(cur)
                    cur = perm[cur]
                out.append(o)
        return out

    return {
        "cells": cells,
        "syts": syts,
        "rho": rho,
        "prom": prom,
        "r_orbs": get_orbits(rho),
        "p_orbs": get_orbits(prom),
        "asc": asc_cnt,
        "hdes": hdes_cnt,
        "des": des_cnt,
        "maj": maj_val,
        "inv": inv_val,
        "dn_sets": dn_sets,
        "up_sets": up_sets,
    }


def orbit_averages(orbs: list[list[int]], vals: list[int]) -> set[Fraction]:
    return {Fraction(sum(vals[i] for i in o), len(o)) for o in orbs}


def rho_fam2(n: int, a: int, b: int) -> tuple[int, int]:
    if a == 1 and b == n:
        return (n, 1)
    if a == 1:
        return (n, b)
    if b == n:
        return (a, 1)
    if a == b + 2:
        return (b, a)
    return (a - 1, b + 1)


def rho_fam1(n: int, a: int, b: int) -> tuple[int, int]:
    if a == 1:
        return (2, n) if b == 3 else (2, b - 1)
    if a == n:
        return (1, n) if b == 2 else (1, b)
    if b == 2:
        return (a, n)
    if b == a + 2:
        return (a + 2, a)
    return (a + 1, b - 1)


def gen_skew_shapes(n: int) -> list[tuple[tuple[int, int], ...]]:
    out: list[tuple[tuple[int, int], ...]] = []

    def bt(r: int, prev_mu: int, prev_lam: int, rem: int, cur: list[tuple[int, int]]) -> None:
        if rem == 0:
            if cur and cur[-1][0] == 0:
                out.append(tuple(cur))
            return
        if r >= n:
            return
        for mu in range(0, prev_mu + 1):
            for lam in range(mu + 1, min(prev_lam, mu + rem) + 1):
                bt(r + 1, mu, lam, rem - (lam - mu), cur + [(mu, lam)])

    for first_lam in range(1, n + 1):
        for first_mu in range(0, first_lam):
            if first_lam - first_mu <= n:
                bt(1, first_mu, first_lam, n - (first_lam - first_mu), [(first_mu, first_lam)])
    return out


def partitions_desc(n: int, mx: int | None = None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for r in partitions_desc(n - k, k):
            yield (k,) + r


def conjugate(lam: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(1 for x in lam if x > c) for c in range(lam[0]))


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    audit = ast_audit_zero_float(this_file)
    print(f"AST_AUDIT: {audit[0]}/{audit[1]}/{audit[2]} PASS")

    cert_records: list[str] = []

    # -------------------------------------------------------------------------
    # PART 1: Universal Path-Indicator & (asc - hdes) 0-Homomesy, Table 1,
    #         Core-Stripping Invariance, & Self-Conjugate / Rectangle Homomesy
    # -------------------------------------------------------------------------
    benchmarks = [
        ("(2,1)", [(0, 0), (0, 1), (1, 0)], 2, 2),
        ("(3,2,1)", [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)], 6, 12),
        ("(3,3,3)", [(r, c) for r in range(3) for c in range(3)], 8, 8),
        ("(3,3,2)", [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1)], 8, 8),
        ("(4,2,1,1)", [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (2, 0), (3, 0)], 10, 120),
        ("(4,4,4)", [(r, c) for r in range(3) for c in range(4)], 66, 112200),
        ("(4,3,2,1)", [(r, c) for r, L in enumerate((4, 3, 2, 1)) for c in range(L)], 100, 25225200),
    ]
    core_333_orbs = None
    core_332_orbs = None
    for name, cells, exp_max, exp_ord in benchmarks:
        res = compute_rowmotion_and_promotion(cells)
        r_sizes = [len(o) for o in res["r_orbs"]]
        assert max(r_sizes) == exp_max and math.lcm(*r_sizes) == exp_ord, (
            f"Table-1 mismatch on {name}: max={max(r_sizes)}, ord={math.lcm(*r_sizes)}"
        )
        # Universal 0-homomesy for asc - hdes AND for every single join-irreducible indicator!
        diff_ah = [res["asc"][i] - res["hdes"][i] for i in range(len(res["syts"]))]
        assert orbit_averages(res["r_orbs"], diff_ah) == {Fraction(0)}
        all_jis = set().union(*res["dn_sets"])
        for j in all_jis:
            ind = [
                (1 if j in res["dn_sets"][i] else 0) - (1 if j in res["up_sets"][i] else 0)
                for i in range(len(res["syts"]))
            ]
            assert orbit_averages(res["r_orbs"], ind) == {Fraction(0)}

        if name == "(3,3,3)":
            core_333_orbs = Counter(r_sizes)
            assert orbit_averages(res["r_orbs"], res["asc"]) == {Fraction(2)}
            assert orbit_averages(res["r_orbs"], res["des"]) == {Fraction(4)}
            assert orbit_averages(res["r_orbs"], res["inv"]) == {Fraction(9, 2)}
            assert Counter(len(o) for o in res["p_orbs"]) == Counter({9: 4, 3: 2})
        elif name == "(3,3,2)":
            core_332_orbs = Counter(r_sizes)
            assert Counter(len(o) for o in res["p_orbs"]) == Counter({9: 4, 3: 2})
        elif name == "(4,4,4)":
            assert orbit_averages(res["r_orbs"], res["asc"]) == {Fraction(3)}
            assert orbit_averages(res["r_orbs"], res["des"]) == {Fraction(5)}
            assert len(orbit_averages(res["r_orbs"], res["inv"])) > 1
        elif name == "(4,3,2,1)":
            assert len(res["r_orbs"]) == 40
            assert orbit_averages(res["r_orbs"], res["asc"]) == {Fraction(3)}
            assert orbit_averages(res["r_orbs"], res["des"]) == {Fraction(9, 2)}
            assert orbit_averages(res["r_orbs"], res["maj"]) == {Fraction(45, 2)}
            assert orbit_averages(res["r_orbs"], res["inv"]) == {Fraction(10)}
            # Verify all 40 orbits are individually transpose-fixed!
            idx_of = {t: i for i, t in enumerate(res["syts"])}
            orb_id = {x: oi for oi, o in enumerate(res["r_orbs"]) for x in o}
            for oi, o in enumerate(res["r_orbs"]):
                t0 = res["syts"][o[0]]
                grid = {res["cells"][i]: t0[i] for i in range(len(cells))}
                t_tr = tuple(grid[(c, r)] for r, c in res["cells"])
                assert orb_id[idx_of[t_tr]] == oi
        elif name == "(4,2,1,1)":
            assert orbit_averages(res["r_orbs"], res["des"]) == {Fraction(7, 2)}
            assert orbit_averages(res["r_orbs"], res["inv"]) == {Fraction(13, 2)}
            assert len(orbit_averages(res["r_orbs"], res["asc"])) > 1
            # Verify exactly 12 of 14 orbits are transpose-fixed (2 swapped!)
            idx_of = {t: i for i, t in enumerate(res["syts"])}
            orb_id = {x: oi for oi, o in enumerate(res["r_orbs"]) for x in o}
            fixed_cnt = 0
            for oi, o in enumerate(res["r_orbs"]):
                t0 = res["syts"][o[0]]
                grid = {res["cells"][i]: t0[i] for i in range(len(cells))}
                t_tr = tuple(grid[(c, r)] for r, c in res["cells"])
                if orb_id[idx_of[t_tr]] == oi:
                    fixed_cnt += 1
            assert (fixed_cnt, len(res["r_orbs"])) == (12, 14)

    assert core_333_orbs == core_332_orbs == Counter({2: 1, 4: 4, 8: 3})
    print("PART 1 PASS: Universal path-indicator & (asc-hdes) 0-homomesy, Table 1, core-stripping, & (4,3,2,1)/(4,4,4)/(4,2,1,1) homomesy")
    cert_records.append("P1:4321_40orbs_trans_fixed:4211_12of14:444_asc3_des5")

    # -------------------------------------------------------------------------
    # PART 2: Infinite Non-Distributive Parity-Dichotomy Family C_n (n = 3..10)
    # -------------------------------------------------------------------------
    for n in range(3, 11):
        cells = [(0, 2)] + [(r, 1) for r in range(1, n - 1)] + [(n - 1, 0)]
        assert not is_distributive(cells)
        res = compute_rowmotion_and_promotion(cells)
        assert len(res["syts"]) == n * (n - 1)
        # Verify exact closed-form rho_fam2 and invariant (a+b) mod (n-1)
        for i, t in enumerate(res["syts"]):
            a, b = t[0], t[-1]
            rt = res["syts"][res["rho"][i]]
            ra, rb = rt[0], rt[-1]
            assert (ra, rb) == rho_fam2(n, a, b)
            assert (ra + rb) % (n - 1) == (a + b) % (n - 1)
        r_orbs = Counter(len(o) for o in res["r_orbs"])
        p_orbs = Counter(len(o) for o in res["p_orbs"])
        assert p_orbs == Counter({n: n - 1})
        if n % 2 == 0:
            assert r_orbs == Counter({n: n - 1}) == p_orbs
        else:
            half = (n - 1) // 2
            assert r_orbs == Counter({n - 1: half, n + 1: half})
            assert r_orbs != p_orbs
    print("PART 2 PASS: Infinite non-distributive parity-dichotomy family C_n = C_1 + C_{n-2} + C_1 verified for n=3..10")
    cert_records.append("P2:Cn_3..10_parity_dichotomy")

    # -------------------------------------------------------------------------
    # PART 3: Infinite Non-Distributive Single-Cycle Family H_n (n = 4..10)
    # -------------------------------------------------------------------------
    for n in range(4, 11):
        cells = [(0, 1), (0, 2)] + [(r, 1) for r in range(1, n - 2)] + [(n - 2, 0)]
        assert not is_distributive(cells)
        res = compute_rowmotion_and_promotion(cells)
        assert len(res["syts"]) == n * (n - 2)
        for i, t in enumerate(res["syts"]):
            a, b = t[-1], t[1]
            rt = res["syts"][res["rho"][i]]
            assert (rt[-1], rt[1]) == rho_fam1(n, a, b)
        assert Counter(len(o) for o in res["r_orbs"]) == Counter({n * (n - 2): 1})
        assert Counter(len(o) for o in res["p_orbs"]) == Counter({n * (n - 2): 1})
        # Verify exact first-return map & return times on slice a=1
        for b in range(3, n + 1):
            cur = rho_fam1(n, 1, b)
            steps = 1
            while cur[0] != 1:
                cur = rho_fam1(n, cur[0], cur[1])
                steps += 1
            exp_b = n if b == 3 else b - 1
            exp_tau = n if (n % 2 == 1) else (n - 1 if b % 2 == 1 else n + 1)
            assert cur == (1, exp_b) and steps == exp_tau
    print("PART 3 PASS: Infinite non-distributive single-cycle family H_n = Hook(2,1^{n-3}) + C_1 verified for n=4..10")
    cert_records.append("P3:Hn_4..10_single_cycle_first_return")

    # -------------------------------------------------------------------------
    # PART 4: Exhaustive Converse Atlas (n=3..6 skew, n<=10 straight) &
    #         Connected Non-Distributive Matching Family K_k = (k+2,2,2)/(1,1,0)
    # -------------------------------------------------------------------------
    atlas_counts: list[tuple[int, int, int]] = []
    for n, exp_nd, exp_match in [(3, 1, 0), (4, 21, 12), (5, 159, 22), (6, 875, 39)]:
        shapes = gen_skew_shapes(n)
        nd = 0
        matches = 0
        for sh in shapes:
            cells = [(r, c) for r, (mu, lam) in enumerate(sh) for c in range(mu, lam)]
            if is_distributive(cells):
                continue
            nd += 1
            res = compute_rowmotion_and_promotion(cells)
            if sorted(len(o) for o in res["r_orbs"]) == sorted(len(o) for o in res["p_orbs"]):
                matches += 1
        assert (nd, matches) == (exp_nd, exp_match), f"Atlas mismatch at n={n}: {(nd, matches)}"
        atlas_counts.append((n, nd, matches))

    # Zero non-distributive straight-shape matches for n <= 10 (|SYT| <= 900)
    seen_conj: set[tuple[int, ...]] = set()
    nd_straight_checked = 0
    for n in range(6, 11):
        for lam in partitions_desc(n):
            key = min(lam, conjugate(lam))
            if key in seen_conj:
                continue
            seen_conj.add(key)
            cells = [(r, c) for r, L in enumerate(lam) for c in range(L)]
            if is_distributive(cells):
                continue
            # Hook-length check to ensure |SYT| <= 900
            if len(syt_of_skew(cells)) > 900:
                continue
            nd_straight_checked += 1
            res = compute_rowmotion_and_promotion(cells)
            assert sorted(len(o) for o in res["r_orbs"]) != sorted(len(o) for o in res["p_orbs"])
    assert nd_straight_checked == 29

    # Connected non-distributive family K_k = (k+2, 2, 2)/(1, 1, 0) for k = 1..6 (n = 5..10)
    for k in range(1, 7):
        cells = [(0, c) for c in range(1, k + 2)] + [(1, 1), (2, 0), (2, 1)]
        assert not is_distributive(cells)
        res = compute_rowmotion_and_promotion(cells)
        ro = Counter(len(o) for o in res["r_orbs"])
        po = Counter(len(o) for o in res["p_orbs"])
        assert ro == po, f"Connected K_{k} mismatch: {ro} vs {po}"
        assert ro[k + 3] == k + 1
        if k % 3 == 1:
            assert ro[(2 * k + 7) // 3] == 1

    print(f"PART 4 PASS: Exhaustive skew converse atlas {atlas_counts}, 0/29 straight matches (n<=10), & connected K_1..K_6 exact match")
    cert_records.append(f"P4:atlas={atlas_counts}:straight=0/{nd_straight_checked}:K1..K6=ok")

    digest = hashlib.sha256("|".join(cert_records).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
