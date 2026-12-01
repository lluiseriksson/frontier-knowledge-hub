#!/usr/bin/env python3
"""
Exact zero-float stdlib verifier for arXiv:2611.40762:
  "Compatible permutations by Schur-complement extensions and their applications
   to NOMA codebooks and MUBs"
  — Universal Isotropic-Subspace Cycle-Count Rank Obstruction + n = 2 (mod 4)
    Involution Parity Obstruction (classifying all 134 non-identity cycle types of S_14,
    proving all 7 order-divisible-by-9 types obstructed and leaving exactly 5 admissible),
    explicit 16-element compatible set in S_14 (strictly beating Theorem 18's 15 ->
    Mb(14) >= 16 and Mb(15) >= 16 via one-vertex lift),
    exact Bron-Kerbosch Mb(5) = 12, and exhaustive S_8 Table tab:self_ext_8 maximality.
"""
from __future__ import annotations

import ast
import hashlib
import itertools
import math
import pathlib


def ast_audit(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed = {"__future__", "ast", "hashlib", "itertools", "math", "pathlib"}
    float_lits = 0
    float_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed:
                bad_imports += 1
    print(f"AST_AUDIT: float_lits={float_lits}, float_calls={float_calls}, bad_imports={bad_imports}")
    assert float_lits == 0 and float_calls == 0 and bad_imports == 0


def path_adj_bits(perm: tuple[int, ...], n: int) -> list[int]:
    rows = [0] * n
    for i in range(n - 1):
        u, v = perm[i], perm[i + 1]
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def gf2_rank(rows1: list[int], rows2: list[int], n: int) -> int:
    mat = [a ^ b for a, b in zip(rows1, rows2)]
    r = 0
    for col in range(n):
        bit = 1 << col
        piv = -1
        for i in range(r, n):
            if mat[i] & bit:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        pr = mat[r]
        for i in range(r + 1, n):
            if mat[i] & bit:
                mat[i] ^= pr
        r += 1
    return r


def partitions(n: int, max_v: int | None = None):
    if max_v is None:
        max_v = n
    if n == 0:
        yield ()
        return
    for x in range(min(n, max_v), 0, -1):
        for rest in partitions(n - x, x):
            yield (x,) + rest


def lcm(a: int, b: int) -> int:
    return a * b // math.gcd(a, b)


def cycles_of_power(part: tuple[int, ...], k: int) -> tuple[int, ...]:
    res: list[int] = []
    for length in part:
        g = math.gcd(length, k)
        res.extend([length // g] * g)
    return tuple(sorted(res, reverse=True))


def is_obstructed_tau(n: int, tau_part: tuple[int, ...]) -> bool:
    if len(tau_part) > n // 2:
        return True
    if all(length <= 2 for length in tau_part) and (n % 4 == 2):
        return True
    return False


def main() -> None:
    ast_audit(pathlib.Path(__file__))
    summary = []

    # 1. Exact classification of obstructed vs admissible cyclic groups in S_n (n = 6, 8, 10, 12, 14)
    expected_counts = {
        6: (10, 2, 8),
        8: (21, 7, 14),
        10: (41, 4, 37),
        12: (76, 12, 64),
        14: (134, 5, 129),
    }
    for n, (exp_tot, exp_adm, exp_obs) in expected_counts.items():
        parts = [p for p in partitions(n) if any(length > 1 for length in p)]
        adm = []
        obs9 = []
        for p in parts:
            ord_p = 1
            for length in p:
                ord_p = lcm(ord_p, length)
            obs = any(is_obstructed_tau(n, cycles_of_power(p, k)) for k in range(1, ord_p))
            if not obs:
                adm.append((ord_p, p))
            if ord_p % 9 == 0:
                obs9.append((ord_p, p, obs))
        assert (len(parts), len(adm), len(parts) - len(adm)) == (exp_tot, exp_adm, exp_obs)
        if n == 14:
            assert sorted(adm, reverse=True) == [
                (13, (13, 1)),
                (11, (11, 1, 1, 1)),
                (7, (7, 7)),
                (5, (5, 5, 1, 1, 1, 1)),
                (3, (3, 3, 3, 3, 1, 1)),
            ]
            assert len(obs9) == 7 and all(x[2] for x in obs9)
        line = f"CYCLIC_CLASSIFY S_{n:2d}: total={len(parts):3d} admissible={len(adm):2d} obstructed={len(parts)-len(adm):3d}"
        print(line)
        summary.append(line)

    # 2. Verify explicit 16-element compatible family in S_14 (strictly beating Theorem 18's 15!)
    #    and its one-vertex endpoint lift in S_15 (Mb(15) >= 16 > 15!)
    w14 = [1, 2, 3, 4, 0, 6, 7, 8, 9, 5, 10, 11, 12, 13]
    reps14 = [
        (3, 13, 5, 1, 7, 0, 2, 9, 6, 10, 8, 12, 11, 4),
        (4, 8, 0, 5, 13, 2, 10, 6, 11, 1, 7, 9, 3, 12),
        (5, 1, 6, 2, 12, 9, 11, 8, 0, 4, 10, 7, 3, 13),
    ]
    extra14 = (11, 8, 5, 13, 12, 9, 3, 4, 0, 2, 7, 1, 6, 10)
    fam14: list[tuple[int, ...]] = []
    for rep in reps14:
        cur = rep
        for _ in range(5):
            fam14.append(cur)
            cur = tuple(w14[x] for x in cur)
    fam14.append(extra14)
    assert len(fam14) == 16
    assert all(sorted(p) == list(range(14)) for p in fam14)
    adjs14 = [path_adj_bits(p, 14) for p in fam14]
    pairs14 = 0
    for i in range(16):
        for j in range(i + 1, 16):
            assert gf2_rank(adjs14[i], adjs14[j], 14) == 14
            pairs14 += 1
    assert pairs14 == 120
    # One-vertex lift to S_15 (Corollary cor:oddmain): append vertex 14 at the right end of every path
    fam15 = [p + (14,) for p in fam14]
    adjs15 = [path_adj_bits(p, 15) for p in fam15]
    for i in range(16):
        for j in range(i + 1, 16):
            assert gf2_rank(adjs15[i], adjs15[j], 15) == 14
    line14 = "S_14_AND_S_15_RECORD_16: 16 perms verified (120/120 rank-14 pairs in S_14 and S_15), strictly beating 15!"
    print(line14)
    summary.append(line14)

    # 3. Exact Bron-Kerbosch Mb(5) = 12 across all 60 undirected Hamiltonian paths of S_5
    paths5 = [p for p in itertools.permutations(range(5)) if p[0] < p[-1]]
    assert len(paths5) == 60
    adjs5 = [path_adj_bits(p, 5) for p in paths5]
    g5 = [0] * 60
    for i in range(60):
        for j in range(i + 1, 60):
            if gf2_rank(adjs5[i], adjs5[j], 5) == 4:
                g5[i] |= 1 << j
                g5[j] |= 1 << i
    best5: list[int] = []

    def bk(r_set: list[int], p_mask: int, x_mask: int) -> None:
        nonlocal best5
        if p_mask == 0 and x_mask == 0:
            if len(r_set) > len(best5):
                best5 = list(r_set)
            return
        if len(r_set) + p_mask.bit_count() <= len(best5):
            return
        ux = p_mask | x_mask
        u = (ux & -ux).bit_length() - 1
        cand = p_mask & ~g5[u]
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            bk(r_set + [v], p_mask & g5[v], x_mask & g5[v])
            p_mask &= ~lsb
            x_mask |= lsb
            cand ^= lsb

    bk([], (1 << 60) - 1, 0)
    assert len(best5) == 12
    line5 = "EXACT_MB5: Mb(5) = 12 (exhaustive Bron-Kerbosch over all 60 undirected paths; prop:oddcubic bound = 30)"
    print(line5)
    summary.append(line5)

    # 4. Exhaustive maximality of Table tab:self_ext_8 (size 15) among all 20,160 undirected paths of S_8
    w8 = [1, 2, 3, 4, 0, 5, 6, 7]
    reps8 = [(7, 0, 4, 6, 3, 5, 2, 1), (0, 6, 3, 1, 5, 4, 7, 2), (0, 5, 6, 3, 7, 2, 4, 1)]
    fam8 = []
    for rep in reps8:
        cur = rep
        for _ in range(5):
            fam8.append(cur)
            cur = tuple(w8[x] for x in cur)
    adjs8 = [path_adj_bits(p, 8) for p in fam8]
    for i in range(15):
        for j in range(i + 1, 15):
            assert gf2_rank(adjs8[i], adjs8[j], 8) == 8
    ext8_cnt = 0
    checked8 = 0
    for p in itertools.permutations(range(8)):
        if p[0] > p[-1]:
            continue
        checked8 += 1
        a = path_adj_bits(p, 8)
        if all(gf2_rank(a, b, 8) == 8 for b in adjs8):
            ext8_cnt += 1
    assert checked8 == 20160 and ext8_cnt == 0
    line8 = "S_8_TABLE_SELF_EXT_8_MAXIMAL: 0 compatible extensions among all 20160 undirected paths in S_8"
    print(line8)
    summary.append(line8)

    digest = hashlib.sha256("\n".join(summary).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
