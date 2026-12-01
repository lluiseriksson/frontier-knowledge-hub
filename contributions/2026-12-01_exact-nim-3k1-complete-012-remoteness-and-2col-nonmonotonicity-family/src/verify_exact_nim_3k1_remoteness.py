#!/usr/bin/env python3
"""
Exact zero-float stdlib verifier for:
  Gurvich, Naumova, Parfenov, & Vyalyi (arXiv:2611.40648),
  "Computing the Remoteness Function of Exact NIM(n, k) with n <= 3k"
  — Complete {0, 1, 2} Smith remoteness classification of Exact NIM(3k+1, k) for all k >= 2,
    sharpness of the n <= 3k right-column monotonicity threshold,
    universal 2-column {0, 1, 2, 3} non-monotonicity family y_{k,t},
    and sporadic k = 2 high-remoteness exceptions.
"""
from __future__ import annotations

import ast
import functools
import hashlib
import pathlib


def ast_audit(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed = {"__future__", "ast", "functools", "hashlib", "pathlib"}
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


def solve_012(n: int, k: int):
    @functools.lru_cache(maxsize=None)
    def rem(c1: int, c2: int) -> int:
        if c1 + c2 < k:
            return 0
        children = set()
        for a in range(max(0, k - c2), min(k, c1) + 1):
            b = k - a
            for b0 in range(b + 1):
                b1 = b - b0
                children.add(rem(c1 - a + b1, c2 - b))
        evens = [r for r in children if r % 2 == 0]
        if evens:
            return min(evens) + 1
        return max(children) + 1

    return rem


def r_closed_3k1(k: int, c1: int, c2: int) -> int:
    if c1 + c2 < k:
        return 0
    if c1 + c2 < 2 * k:
        return 1
    if c2 < k and c1 + 2 * c2 <= 3 * k - 1:
        return 2
    if (2 * k <= c2 and c1 + c2 <= 3 * k - 1) or (c1 == k + 2 and c2 == 2 * k - 1):
        return 4
    if 2 * k <= c2 and 3 * k <= c1 + c2:
        return 5
    return 3


def solve_0123(n: int, k: int):
    @functools.lru_cache(maxsize=None)
    def rem(c1: int, c2: int, c3: int) -> int:
        if c1 + c2 + c3 < k:
            return 0
        children = set()
        for a in range(max(0, k - c2 - c3), min(k, c1) + 1):
            for b in range(max(0, k - a - c3), min(k - a, c2) + 1):
                c = k - a - b
                for b1 in range(b + 1):
                    for c2_ in range(c + 1):
                        for c1_ in range(c - c2_ + 1):
                            children.add(rem(c1 - a + b1 + c1_, c2 - b + c2_, c3 - c))
        evens = [r for r in children if r % 2 == 0]
        if evens:
            return min(evens) + 1
        return max(children) + 1

    return rem


def main() -> None:
    ast_audit(pathlib.Path(__file__))
    summary = []

    # 1. Exact 6-class closed-form Smith remoteness on {0,1,2} for Exact NIM(3k+1, k), k = 2..15
    total_states_3k1 = 0
    for k in range(2, 16):
        n = 3 * k + 1
        rem = solve_012(n, k)
        counts = [0] * 6
        nonmono = []
        for c1 in range(n + 1):
            for c2 in range(n + 1 - c1):
                r_dp = rem(c1, c2)
                r_cf = r_closed_3k1(k, c1, c2)
                assert r_dp == r_cf, f"Mismatch k={k}, c1={c1}, c2={c2}: dp={r_dp} vs cf={r_cf}"
                counts[r_dp] += 1
                total_states_3k1 += 1
                if rem(c2, 0) % 2 == 1 and r_dp % 2 == 0:
                    nonmono.append((n - c1 - c2, c1, c2, rem(c2, 0), r_dp))
        expected_counts = [
            k * (k + 1) // 2,
            k * (3 * k + 1) // 2,
            k * (k + 1) // 2,
            (3 * k * k + 7 * k - 2) // 2,
            k * (k + 1) // 2 + 1,
            2 * k + 3,
        ]
        assert counts == expected_counts, f"Count mismatch at k={k}: {counts} vs {expected_counts}"
        assert sum(counts) == (n + 1) * (n + 2) // 2
        assert nonmono == [(0, k + 2, 2 * k - 1, 1, 4)], f"Unexpected nonmono at k={k}: {nonmono}"
    line1 = f"NIM_3K1_012_EXACT_CLOSED_FORM: k=2..15 ({total_states_3k1} states, 0 mismatches, unique anomaly (k+2,2k-1) R=4)"
    print(line1)
    summary.append(line1)

    # 2. Sharpness contrast: 2k <= n <= 3k (k = 2..8) has ZERO right-column non-monotonicity on {0,1,2}
    total_states_le3k = 0
    for k in range(2, 9):
        for n in range(2 * k, 3 * k + 1):
            rem = solve_012(n, k)
            for c1 in range(n + 1):
                for c2 in range(n + 1 - c1):
                    r_dp = rem(c1, c2)
                    assert r_dp == r_closed_3k1(k, c1, c2)
                    assert not (rem(c2, 0) % 2 == 1 and r_dp % 2 == 0)
                    total_states_le3k += 1
    line2 = f"NIM_LE_3K_MONOTONICITY_SHARP: k=2..8, 2k<=n<=3k ({total_states_le3k} states, 0 non-monotone P-pos)"
    print(line2)
    summary.append(line2)

    # 3. Complete 2-column {0,1,2,3} right-column non-monotonicity census for NIM(3k+1, k), k = 2..5
    for k in range(2, 6):
        n = 3 * k + 1
        rem = solve_0123(n, k)
        nonmono_2col = []
        for c1 in range(n + 1):
            for c2 in range(n + 1 - c1):
                for c3 in range(n + 1 - c1 - c2):
                    r_msb = rem(c2 + c3, 0, 0)
                    r_full = rem(c1, c2, c3)
                    if r_msb % 2 == 1 and r_full % 2 == 0:
                        nonmono_2col.append((n - c1 - c2 - c3, c1, c2, c3, r_msb, r_full))
        expected_family = [(0, k + 2, 2 * k - 1 - t, t, 1, 4) for t in range(k - 1, -1, -1)]
        if k == 2:
            expected_all = [(0, 0, 0, 7, 3, 10), (0, 0, 3, 4, 3, 8), (0, 0, 4, 3, 3, 8)] + expected_family
        else:
            expected_all = expected_family
        assert sorted(nonmono_2col) == sorted(expected_all), f"2-col mismatch at k={k}: {nonmono_2col}"
        # Also confirm t = k boundary becomes an N-position!
        assert rem(k + 2, k - 1, k) % 2 == 1
        line_k = f"NIM_{n}_{k}_2COL_NONMONO: count={len(nonmono_2col)} exact={sorted(nonmono_2col)}"
        print(line_k)
        summary.append(line_k)

    # 4. Next step past boundary: n = 3k + 2 on {0,1,2} for k = 2..8
    for k in range(2, 9):
        n = 3 * k + 2
        rem = solve_012(n, k)
        ex = []
        for c1 in range(n + 1):
            for c2 in range(n + 1 - c1):
                if rem(c2, 0) % 2 == 1 and rem(c1, c2) % 2 == 0:
                    ex.append((n - c1 - c2, c1, c2, rem(c2, 0), rem(c1, c2)))
        if k == 2:
            assert sorted(ex) == [(0, 1, 7, 3, 6), (0, 2, 6, 3, 6), (1, 4, 3, 1, 4)]
        else:
            assert sorted(ex) == sorted([
                (1, k + 2, 2 * k - 1, 1, 4),
                (0, k + 3, 2 * k - 1, 1, 4),
                (0, k + 4, 2 * k - 2, 1, 4),
            ])
    line4 = "NIM_3K2_012_NONMONO: k=2 [(0,1,7) R=6, (0,2,6) R=6, (1,4,3) R=4]; k=3..8 exact 3-element R=4 family"
    print(line4)
    summary.append(line4)

    digest = hashlib.sha256("\n".join(summary).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
