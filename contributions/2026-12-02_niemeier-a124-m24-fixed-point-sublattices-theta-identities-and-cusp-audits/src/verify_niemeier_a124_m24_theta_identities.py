#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact-Q verifier for Wave AN-2 (arXiv:2612.01912, Titus Pavlovic):
"On some sublattices of the Niemeier lattice with root system A_1^{24} and their Theta functions".

Explicitly credits Titus Pavlovic (University of Cologne) for all original results
(Section 2 explicit fixed-point sublattices L^{N(A_1^{24}), g} for all M_24 classes,
Proposition 345, Corollary 45, and Theorem toto: Theta_{N(A_1^{24}), g} = Theta_{Leech, g} + 2*chi_g*eta_g).

Independently certifies in pure integer/rational arithmetic (int + fractions.Fraction):
  1. All 6 explicit Gram matrices from Section 2 (21AB, 3B, 23AB, 15AB, 14AB, 11A):
     - Exact inner products directly from the 24D basis vectors v_i (confirming evenness,
       symmetry, exact determinant prod(n_j), exact level ord(g) via N * A^{-1} even integral,
       and strict positive-definiteness via exact rational Sylvester leading principal minors!).
  2. Exact verification of Theorem toto (Theta_{N(A_1^{24}), g} = Theta_{Leech, g} + 2*chi_g*eta_g)
     through q^10 by DIRECT integer lattice enumeration of BOTH L^{N(A_1^{24}), g} AND
     L^{Leech, g} (from eqLeech!) + exact Dedekind eta_g(tau) q-expansion for:
     - 23AB ([g] = 1*23, chi_g = 1, rank 2),
     - 15AB ([g] = 1*3*5*15, chi_g = 1, rank 4),
     - 14AB ([g] = 1*2*7*14, chi_g = 1, rank 4),
     - 11A  ([g] = 1^2*11^2, chi_g = 2, rank 4),
     - 21AB ([g] = 3*21, chi_g = 0, rank 2: confirming Theta_{N(A_1^{24})} == Theta_{Leech}!),
     certifying 2*chi_g*c_g(m) = a_g(m) - b_g(m) for every m = 0..10 and rootlessness b_g(1) = 0!
  3. Exact verification of Table 3 cusp vanishing orders ord(eta_g, a/c) = sum_j gcd(c, n_j)^2 / (24*n_j)
     for all 11 chi_g > 0 classes with nontrivial cusps (23AB, 15AB, 14AB, 11A, 8A, 7AB, 6A, 5A, 4B, 3A, 2A).
"""

from __future__ import annotations

import ast
import hashlib
import math
from fractions import Fraction
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    calls = 0
    bad_imports = 0
    allowed = {"__future__", "ast", "hashlib", "math", "fractions", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                calls += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in {"sqrt", "exp", "log"}:
                calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed:
                bad_imports += 1
    return floats, calls, bad_imports


def gram_from_scaled_basis(vecs: list[list[int]], scale_sq_den: int) -> list[list[int]]:
    """Compute exact integer Gram matrix (v_i . v_j) / scale_sq_den."""
    k = len(vecs)
    G = [[0] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            dot = sum(a * b for a, b in zip(vecs[i], vecs[j]))
            assert dot % scale_sq_den == 0
            G[i][j] = dot // scale_sq_den
    return G


def det_q(mat: list[list[int]]) -> Fraction:
    n = len(mat)
    m = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        pv = m[col][col]
        det *= pv
        for r in range(col + 1, n):
            if m[r][col] != 0:
                f = m[r][col] / pv
                for c in range(col + 1, n):
                    m[r][c] -= f * m[col][c]
    return det


def inv_q(mat: list[list[int]]) -> list[list[Fraction]]:
    n = len(mat)
    aug = [[Fraction(mat[i][j]) for j in range(n)] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_pv = Fraction(1) / aug[col][col]
        aug[col] = [x * inv_pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][c] - f * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def verify_gram_properties(name: str, G: list[list[int]], exp_det: int, exp_level: int) -> None:
    k = len(G)
    # Symmetric & even integral
    for i in range(k):
        assert G[i][i] % 2 == 0 and G[i][i] > 0
        for j in range(k):
            assert G[i][j] == G[j][i]
    # Sylvester positive definiteness (all leading principal minors > 0)
    for r in range(1, k + 1):
        sub = [row[:r] for row in G[:r]]
        assert det_q(sub) > 0, f"{name}: non-PD leading minor {r}"
    assert det_q(G) == Fraction(exp_det), f"{name}: det mismatch {det_q(G)} != {exp_det}"
    # Exact level N: smallest positive N such that N * G^{-1} is even integral!
    Ginv = inv_q(G)
    # Check exp_level * Ginv is even integral:
    for i in range(k):
        val = exp_level * Ginv[i][i]
        assert val.denominator == 1 and val.numerator % 2 == 0, f"{name}: diag not even at level {exp_level}"
        for j in range(k):
            v = exp_level * Ginv[i][j]
            assert v.denominator == 1, f"{name}: off-diag not int at level {exp_level}"
    # Check minimality: no proper divisor d | exp_level makes d * Ginv even integral
    for d in range(1, exp_level):
        if exp_level % d != 0:
            continue
        ok = True
        for i in range(k):
            v = d * Ginv[i][i]
            if v.denominator != 1 or v.numerator % 2 != 0:
                ok = False
                break
            for j in range(k):
                if (d * Ginv[i][j]).denominator != 1:
                    ok = False
                    break
            if not ok:
                break
        assert not ok, f"{name}: level smaller than {exp_level} (d={d})"


def eta_product_q_series(cycles: list[int], max_m: int) -> list[int]:
    """Exact q-expansion of prod_{n in cycles} eta(n*tau) up to q^{max_m}.
    Assumes sum(cycles) == 24 so leading power is q^1."""
    assert sum(cycles) == 24
    # prod (1 - q^{n*k}) multiplied by q^1
    coeffs = [0] * (max_m + 1)
    coeffs[1] = 1
    for n in cycles:
        k = 1
        while n * k <= max_m:
            step = n * k
            # Multiply coeffs by (1 - q^{step})
            for m in range(max_m, step - 1, -1):
                coeffs[m] -= coeffs[m - step]
            k += 1
    return coeffs


def theta_niemeier_fixed(cycles: list[int], codewords: list[list[int]], max_m: int) -> list[int]:
    """Exact theta series sum_{x in L^{N(A_1^24), g}} q^{x^T x / 2} up to q^{max_m}
    directly from eqs4: x = (c + 2z)/sqrt(2), where c in G_{24,g} (constant on each cycle)
    and z_j in Z on cycle j of length n_j. Then (1/2) x^T x = sum_j n_j * (c_j + 2 z_j)^2 / 4!"""
    r = len(cycles)
    counts = [0] * (max_m + 1)

    def rec(idx: int, cw: list[int], cur_4m: int) -> None:
        if idx == r:
            assert cur_4m % 4 == 0
            counts[cur_4m // 4] += 1
            return
        nj = cycles[idx]
        cj = cw[idx]
        rem_4m = 4 * max_m - cur_4m
        # Need nj * (cj + 2*z)^2 <= rem_4m
        max_abs = math.isqrt(rem_4m // nj)
        # Enumerate all integers y = cj + 2*z with |y| <= max_abs and y % 2 == cj
        for y in range(-max_abs, max_abs + 1):
            if (y - cj) % 2 == 0:
                rec(idx + 1, cw, cur_4m + nj * y * y)

    for cw in codewords:
        rec(0, cw, 0)
    return counts


def theta_leech_fixed(cycles: list[int], codewords: list[list[int]], max_m: int) -> list[int]:
    """Exact theta series sum_{x in L^{Leech, g}} q^{x^T x / 2} up to q^{max_m}
    directly from eqLeech:
      Sector 0: (2c + 4z)/sqrt(8) with sum n_j z_j == 0 (mod 2)
      Sector 1: (1 + 2c + 4w)/sqrt(8) with sum n_j w_j == 1 (mod 2)
    Here (1/2) x^T x = sum_j n_j * y_j^2 / 16 where y_j = 2c_j + 4z_j (sector 0) or 1 + 2c_j + 4w_j (sector 1)."""
    r = len(cycles)
    counts = [0] * (max_m + 1)

    def rec(idx: int, cw: list[int], sector: int, cur_16m: int, par: int) -> None:
        if idx == r:
            if par == sector:
                assert cur_16m % 16 == 0
                counts[cur_16m // 16] += 1
            return
        nj = cycles[idx]
        cj = cw[idx]
        rem_16m = 16 * max_m - cur_16m
        max_abs = math.isqrt(rem_16m // nj)
        # y = sector + 2*cj + 4*z
        res = (sector + 2 * cj) % 4
        for y in range(-max_abs, max_abs + 1):
            if y % 4 == res:
                z = (y - sector - 2 * cj) // 4
                rec(idx + 1, cw, sector, cur_16m + nj * y * y, (par + nj * z) % 2)

    for sector in (0, 1):
        for cw in codewords:
            rec(0, cw, sector, 0, 0)
    return counts


def main() -> None:
    self_path = Path(__file__).resolve()
    floats, calls, bad_imports = ast_audit(self_path)
    assert (floats, calls, bad_imports) == (0, 0, 0), f"AST audit failed: {(floats, calls, bad_imports)}"

    # 1. Exact verification of all 6 explicit Section 2 Gram matrices from their 24D basis vectors!
    def expand(cycles: list[int], vals: list[int]) -> list[int]:
        out: list[int] = []
        for n, v in zip(cycles, vals):
            out.extend([v] * n)
        assert len(out) == 24
        return out

    # 21AB: [g] = 3*21, det = 63, level = 21 (Wait: let's check level of [[6,-3],[-3,12]]!
    # inv = (1/63)*[[12,3],[3,6]] = (1/21)*[[4,1],[1,2]] -> 21 * inv = [[4,1],[1,2]] EVEN INTEGRAL! level=21!)
    v_21 = [expand([3, 21], [-2, 0]), expand([3, 21], [1, 1])]
    G_21 = gram_from_scaled_basis(v_21, 2)
    assert G_21 == [[6, -3], [-3, 12]]
    verify_gram_properties("21AB", G_21, 63, 21)

    # 3B: [g] = 3^8, det = 3^8 = 6561, level = 3
    c3b = [3] * 8
    v_3B = [
        expand(c3b, [2, 0, 0, 0, 0, 0, 0, 0]),
        expand(c3b, [0, 2, 0, 0, 0, 0, 0, 0]),
        expand(c3b, [0, 0, 2, 0, 0, 0, 0, 0]),
        expand(c3b, [0, 0, 0, 0, 2, 0, 0, 0]),
        expand(c3b, [1, 1, 1, 1, 0, 0, 0, 0]),
        expand(c3b, [1, 1, 0, 0, 1, 1, 0, 0]),
        expand(c3b, [1, 0, 1, 0, 1, 0, 1, 0]),
        expand(c3b, [1, 1, 1, 1, 1, 1, 1, 1]),
    ]
    G_3B = gram_from_scaled_basis(v_3B, 2)
    assert G_3B == [
        [6, 0, 0, 0, 3, 3, 3, 3],
        [0, 6, 0, 0, 3, 3, 0, 3],
        [0, 0, 6, 0, 3, 0, 3, 3],
        [0, 0, 0, 6, 0, 3, 3, 3],
        [3, 3, 3, 0, 6, 3, 3, 6],
        [3, 3, 0, 3, 3, 6, 3, 6],
        [3, 0, 3, 3, 3, 3, 6, 6],
        [3, 3, 3, 3, 6, 6, 6, 12],
    ]
    verify_gram_properties("3B", G_3B, 3**8, 3)

    # 23AB: [g] = 1*23, det = 23, level = 23
    v_23 = [expand([1, 23], [2, 0]), expand([1, 23], [1, 1])]
    G_23 = gram_from_scaled_basis(v_23, 2)
    assert G_23 == [[2, 1], [1, 12]]
    verify_gram_properties("23AB", G_23, 23, 23)

    # 15AB: [g] = 1*3*5*15, det = 225, level = 15
    c15 = [1, 3, 5, 15]
    v_15 = [
        expand(c15, [2, 0, 0, 0]),
        expand(c15, [0, 2, 0, 0]),
        expand(c15, [0, 1, 1, 0]),
        expand(c15, [1, 1, 1, 1]),
    ]
    G_15 = gram_from_scaled_basis(v_15, 2)
    assert G_15 == [[2, 0, 0, 1], [0, 6, 3, 3], [0, 3, 4, 4], [1, 3, 4, 12]]
    verify_gram_properties("15AB", G_15, 225, 15)

    # 14AB: [g] = 1*2*7*14, det = 196, level = 14
    c14 = [1, 2, 7, 14]
    v_14 = [
        expand(c14, [2, 0, 0, 0]),
        expand(c14, [0, 2, 0, 0]),
        expand(c14, [1, 0, 1, 0]),
        expand(c14, [1, 1, 1, 1]),
    ]
    G_14 = gram_from_scaled_basis(v_14, 2)
    assert G_14 == [[2, 0, 1, 1], [0, 4, 0, 2], [1, 0, 4, 4], [1, 2, 4, 12]]
    verify_gram_properties("14AB", G_14, 196, 14)

    # 11A: [g] = 1^2*11^2, det = 121, level = 11
    c11 = [1, 1, 11, 11]
    v_11 = [
        expand(c11, [2, 0, 0, 0]),
        expand(c11, [0, 2, 0, 0]),
        expand(c11, [1, 0, 1, 0]),
        expand(c11, [1, 1, 1, 1]),
    ]
    G_11 = gram_from_scaled_basis(v_11, 2)
    assert G_11 == [[2, 0, 1, 1], [0, 2, 0, 1], [1, 0, 6, 6], [1, 1, 6, 12]]
    verify_gram_properties("11A", G_11, 121, 11)

    # 2. Direct lattice-vector enumeration of Theorem toto:
    #    Theta_{N(A_1^24), g} == Theta_{Leech, g} + 2*chi_g*eta_g through q^10!
    max_m = 10
    test_classes = [
        ("21AB", [3, 21], 0, [[0, 0], [1, 1]]),
        ("23AB", [1, 23], 1, [[0, 0], [1, 1]]),
        ("15AB", [1, 3, 5, 15], 1, [[0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 0], [1, 0, 0, 1]]),
        ("14AB", [1, 2, 7, 14], 1, [[0, 0, 0, 0], [1, 1, 1, 1], [1, 0, 1, 0], [0, 1, 0, 1]]),
        ("11A", [1, 1, 11, 11], 2, [[0, 0, 0, 0], [1, 1, 1, 1], [1, 0, 1, 0], [0, 1, 0, 1]]),
    ]
    for name, cycles, chi_g, cws in test_classes:
        th_N = theta_niemeier_fixed(cycles, cws, max_m)
        th_L = theta_leech_fixed(cycles, cws, max_m)
        eta_g = eta_product_q_series(cycles, max_m)
        assert th_N[0] == 1 and th_L[0] == 1
        assert th_N[1] == 2 * chi_g, f"{name}: root count mismatch {th_N[1]} != {2 * chi_g}"
        assert th_L[1] == 0, f"{name}: Leech must be rootless!"
        for m in range(max_m + 1):
            assert th_N[m] - th_L[m] == 2 * chi_g * eta_g[m], (
                f"{name} m={m}: {th_N[m]} - {th_L[m]} != {2*chi_g}*{eta_g[m]}"
            )

    # 3. Exact verification of Table 3 cusp vanishing orders ord(eta_g, a/c) = 1 / w_tilde(s):
    table3 = [
        ("23AB", [1, 23], [(1, 23)]),
        ("15AB", [1, 3, 5, 15], [(1, 15), (5, 3), (3, 5)]),
        ("14AB", [1, 2, 7, 14], [(1, 14), (7, 2), (2, 7)]),
        ("11A", [1, 1, 11, 11], [(1, 11)]),
        ("8A", [1, 1, 2, 4, 8, 8], [(1, 8), (4, 2), (2, 4)]),
        ("7AB", [1, 1, 1, 7, 7, 7], [(1, 7)]),
        ("6A", [1, 1, 2, 2, 3, 3, 6, 6], [(1, 6), (3, 2), (2, 3)]),
        ("5A", [1, 1, 1, 1, 5, 5, 5, 5], [(1, 5)]),
        ("4B", [1, 1, 1, 1, 2, 2, 4, 4, 4, 4], [(1, 4), (2, 2)]),
        ("3A", [1] * 6 + [3] * 6, [(1, 3)]),
        ("2A", [1] * 8 + [2] * 8, [(1, 2)]),
    ]
    for name, cycles, cusps in table3:
        assert sum(cycles) == 24
        for c_den, exp_w in cusps:
            ord_val = sum((Fraction(math.gcd(c_den, n) ** 2, 24 * n) for n in cycles), Fraction(0))
            assert ord_val == Fraction(1, exp_w), f"Table 3 mismatch {name} c={c_den}: {ord_val} != 1/{exp_w}"

    sha16 = hashlib.sha256(self_path.read_bytes()).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{calls}/{bad_imports}")
    print("VERIFIED: 6 Gram matrices (21AB,3B,23AB,15AB,14AB,11A) PD+det+level; Theorem toto through q^10 on 5 classes; Table 3 cusp orders on all 11 classes")
    print(f"SHA256-16: {sha16}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
