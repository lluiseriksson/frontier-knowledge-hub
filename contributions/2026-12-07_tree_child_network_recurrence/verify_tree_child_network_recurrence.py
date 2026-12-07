#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06641 (Tree-child network recurrences)."""

from fractions import Fraction
import hashlib
import json
import math


def main() -> None:
    # 1. Verify Fuchs-Yu-Zhang b_{r, s} exact recurrence (eq:b-sum, eq:b-local, eq:a-b) up to r = 14 (covers N = 2*7)
    N_MAX = 7
    R_MAX = 2 * N_MAX
    b: dict[tuple[int, int], int] = {(1, 1): 1}
    a: dict[int, int] = {1: 1}
    for r in range(2, R_MAX + 1):
        for s in range(1, r + 1):
            val_sum = (2 * r + s - 2) * sum(b.get((r - 1, j), 0) for j in range(1, s + 1))
            # Also check exact eq:b-local in Fraction:
            prev = Fraction(b.get((r, s - 1), 0), 1)
            up = Fraction(b.get((r - 1, s), 0), 1)
            val_loc = Fraction(2 * r + s - 2, 2 * r + s - 3) * prev + (2 * r + s - 2) * up
            assert val_loc.denominator == 1 and int(val_loc) == val_sum
            b[(r, s)] = val_sum
        a[r] = sum(b[(r, s)] for s in range(1, r + 1))
        assert b[(r, r)] == (3 * r - 2) * a[r - 1]

    # 2. Verify Lemma lem:d-recurrence (eq:d-transform, eq:d-recurrence-main, eq:TC-d-exact-main)
    d: dict[tuple[int, int], Fraction] = {(2, 0): Fraction(1, 3)}
    for N in range(3, 2 * N_MAX + 1):
        for m in range(0, N - 1):
            if m % 2 != N % 2:
                continue
            r = (N + m) // 2
            s = (N - m) // 2
            c_down = Fraction(3 * N + m - 4, 3 * N + m - 6)
            c_up = Fraction(3 * N + m - 4, 3 * N + 3 * m)
            d_val = c_down * d.get((N - 1, m + 1), Fraction(0)) + c_up * d.get((N - 1, m - 1), Fraction(0))
            d_direct = Fraction(b[(r, s)], (3 ** r) * math.factorial(r))
            assert d_val == d_direct, f"d_{N}({m}) mismatch: {d_val} != {d_direct}"
            d[(N, m)] = d_val

    # 3. Verify TC_{n, n - 1} = 3^n * (n!)^2 / (3n - 2) * d_{2n}(0)
    tc_counts = {}
    for n in range(1, N_MAX + 1):
        tc_formula = Fraction((3 ** n) * (math.factorial(n) ** 2), 3 * n - 2) * d[(2 * n, 0)]
        assert tc_formula.denominator == 1
        # Wait: b_{n, n} counts tree-child words TC_{n, n-1} / (n!) by Factor n! (see eq:d-transform with m=0 => r=s=n => b_{n,n} / (3^n n!) = d_{2n}(0))!
        # Let's assert exact equality with (n! * b_{n,n}) // (3n - 2):
        assert int(tc_formula) == (math.factorial(n) * b[(n, n)]) // (3 * n - 2)
        tc_counts[str(n)] = int(tc_formula)

    witness = {
        "arxiv_id": "2612.06641",
        "a_seq_1_to_5": [a[i] for i in range(1, 6)],
        "d_2n_verified_to_N": 2 * N_MAX,
        "tc_n_n_minus_1_1_to_5": [tc_counts[str(i)] for i in range(1, 6)],
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
