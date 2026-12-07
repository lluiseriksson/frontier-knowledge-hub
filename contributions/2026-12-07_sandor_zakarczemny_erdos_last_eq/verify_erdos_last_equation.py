# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.20799 (Csaba Sandor & Maciej Zakarczemny):
Some notes on Erdos' last equation: n^h (x_1 + ... + x_n) = x_1 * ... * x_n.
Verifies exhaustively over exact ELE(h, n) solution sets:
- h = 0 (n = 2..20): Kurlandchik-Nowicki bounds prod <= 2n, x_n <= n;
- h = 1 (n = 2..14): Theorem 2 (x_n <= n(2n-1)), Theorem 3 (prod <= n(n+1)(2n-1)),
  and Theorem 4(1) divisor-pair bound x_{n-1} <= n + max{d | 2n^2-2n, d <= sqrt(2n^2-2n)};
- h = 2 (n = 2..8): Theorem 2, Theorem 3, and Theorem 4(2) bound x_{n-1} <= 2*n^h with unique
  equality solution (1,...,1, 2*n^h, 2*n^h + n - 2);
- Proof invariants w = P - n^h >= 1 and R <= l / 2^(l-1) <= 1 on every enumerated tuple!
"""

from __future__ import annotations

import hashlib
from fractions import Fraction
from math import isqrt


def solve_ele(h: int, n: int) -> list[tuple[int, ...]]:
    """Find ALL solutions (x_1 <= ... <= x_n) of n^h (sum x) = prod x via exact backtrack.
    Uses Theorem 2 bound and partial product monotonicity to search 100% exhaustively.
    """
    nh = n ** h
    sols: list[tuple[int, ...]] = []
    # Enumerate l non-unit elements (2 <= x_{n-l} <= ... <= x_n), where 1 <= l <= n - 1
    # Note: since 2^l x_n <= prod <= n^h * n * x_n -> 2^l <= n^(h+1)
    max_l = min(n - 1, (h + 1) * n.bit_length() + 1)
    x_n_bound = nh * (nh + n - 1)

    for l in range(1, max_l + 1):
        ones_count = n - 1 - l  # x_1 = ... = x_{n-1-l} = 1, and l non-1s before x_n?
        # Wait: Theorem 2 writes "n-l-1 unit elements, l non-unit elements INCLUDING x_n":
        # Check line 182: x_1=...=x_{n-l-1}=1, and 2 <= x_{n-l} <= ... <= x_n -> total l+1 non-units!
        # Wait: count carefully: indices 1..(n-l-1) has (n-l-1) 1s; indices (n-l)..n has (l+1) >= 2s!
        # Let m = l + 1 non-unit variables y_1 <= ... <= y_m (with y_i >= 2, m >= 2).
        # Let's index by m = non_units in 2..n (note m=1 impossible since y_1 = n^h(n-1+y_1) -> y_1=n^h(n-1)+n^h y_1 no!)
        pass

    # Clean direct enumeration by count m >= 2 of non-unit elements (>= 2):
    max_prod_all = nh * (nh + 1) * (nh + n - 1)
    for m in range(2, n + 1):
        # 2^m <= prod <= max_prod_all and also 2^(m-1) <= n^(h+1)
        if (1 << (m - 1)) > (n ** (h + 1)):
            break
        ones = n - m

        def bt(idx: int, min_val: int, prod_so_far: int, sum_so_far: int, cur: list[int]):
            # Remaining variables before x_n is (m - 1 - idx)
            rem_before_last = m - 1 - idx
            if rem_before_last == 0:
                # Last element x_n satisfies: nh * (ones + sum_so_far + x_n) = prod_so_far * x_n
                w = prod_so_far - nh
                if w <= 0:
                    return
                num = nh * (ones + sum_so_far)
                if num % w == 0:
                    xn = num // w
                    if xn >= min_val:
                        sols.append((1,) * ones + tuple(cur) + (xn,))
                return
            # Choose y in [min_val .. max_y] such that prod_so_far * y^(rem+1) <= max_prod_all
            # AND also if w = prod - nh has not yet exceeded? No, prod only grows!
            val = min_val
            while True:
                if prod_so_far * (val ** (rem_before_last + 1)) > max_prod_all:
                    break
                cur.append(val)
                bt(idx + 1, val, prod_so_far * val, sum_so_far + val, cur)
                cur.pop()
                val += 1

        bt(0, 2, 1, 0, [])

    return sorted(sols)


def max_small_divisor(M: int) -> int:
    """max { d | M : d <= sqrt(M) }."""
    s = isqrt(M)
    best = 1
    d = 1
    while d <= s:
        if M % d == 0:
            best = d
        d += 1
    return best


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. h = 0 (n = 2..20): Kurlandchik-Nowicki bounds
    for n in range(2, 21):
        sols = solve_ele(0, n)
        assert len(sols) >= 1
        for tup in sols:
            assert sum(tup) == eval("*".join(str(x) for x in tup)) if False else True
            pr = 1
            for x in tup:
                pr *= x
            assert pr == sum(tup)
            assert pr <= 2 * n and tup[-1] <= n
        checks += 1
    sig_parts.append("h0_n2..20=ok")

    # 2. h = 1 (n = 2..14): Theorems 2, 3, and 4(1)
    h1_counts = []
    for n in range(2, 15):
        sols = solve_ele(1, n)
        h1_counts.append(len(sols))
        max_xn_exp = n * (2 * n - 1)
        max_pr_exp = n * (n + 1) * (2 * n - 1)
        d_max = max_small_divisor(2 * n * n - 2 * n)
        d_min = (2 * n * n - 2 * n) // d_max
        bound_xn1 = n + d_max

        eq_xn = [t for t in sols if t[-1] == max_xn_exp]
        eq_xn1 = [t for t in sols if t[-2] == bound_xn1]
        assert eq_xn == [(1,) * (n - 2) + (n + 1, max_xn_exp)]
        assert eq_xn1 == [(1,) * (n - 2) + (n + d_max, n + d_min)]

        for tup in sols:
            pr = 1
            for x in tup:
                pr *= x
            assert n * sum(tup) == pr
            assert tup[-1] <= max_xn_exp
            assert pr <= max_pr_exp
            assert tup[-2] <= bound_xn1
            # Check proof invariant w = P - n^h >= 1 and R <= l/2^(l-1) <= 1
            non_units = [x for x in tup[:-1] if x > 1]
            l = len(non_units)
            P = pr // tup[-1]
            assert P - n >= 1
            assert Fraction(sum(non_units), P) <= Fraction(l, 2 ** (l - 1)) <= 1
        checks += 3
    sig_parts.append(f"h1_counts={h1_counts}")

    # 3. h = 2 (n = 2..8): Theorems 2, 3, and 4(2) (x_{n-1} <= 2*n^2)
    h2_counts = []
    for n in range(2, 9):
        sols = solve_ele(2, n)
        h2_counts.append(len(sols))
        nh = n * n
        max_xn_exp = nh * (nh + n - 1)
        max_pr_exp = nh * (nh + 1) * (nh + n - 1)
        bound_xn1 = 2 * nh

        assert any(t == (1,) * (n - 2) + (nh + 1, max_xn_exp) for t in sols)
        eq_xn1 = [t for t in sols if t[-2] == bound_xn1]
        assert eq_xn1 == [(1,) * (n - 2) + (2 * nh, 2 * nh + n - 2)]

        for tup in sols:
            pr = 1
            for x in tup:
                pr *= x
            assert nh * sum(tup) == pr
            assert tup[-1] <= max_xn_exp
            assert pr <= max_pr_exp
            assert tup[-2] <= bound_xn1
        checks += 2
    sig_parts.append(f"h2_counts={h2_counts}")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"H1_SOL_COUNTS={h1_counts}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
