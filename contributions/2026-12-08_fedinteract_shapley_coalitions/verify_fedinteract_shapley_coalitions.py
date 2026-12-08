#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10914 (FedInteract Shapley Interaction Index)."""

from fractions import Fraction
import hashlib
import math


def sii_weight(n, s):
    return Fraction(math.factorial(s) * math.factorial(n - s - 2), math.factorial(n - 1))


def discrete_deriv2(v_fn, S, i, j):
    return v_fn(S | {i, j}) - v_fn(S | {i}) - v_fn(S | {j}) + v_fn(S)


def compute_sii_pair(n, v_fn, i, j):
    rest = [k for k in range(n) if k not in (i, j)]
    acc = Fraction(0, 1)
    for mask in range(1 << len(rest)):
        S = frozenset(rest[b] for b in range(len(rest)) if (mask >> b) & 1)
        w = sii_weight(n, len(S))
        acc += w * discrete_deriv2(v_fn, S, i, j)
    return acc


def check_sii_exact_laws():
    checks = 0
    for n in range(2, 7):
        # 1. Exact weight partition sum_S m_2(S) = 1
        total_w = sum(math.comb(n - 2, s) * sii_weight(n, s) for s in range(n - 1))
        assert total_w == 1
        checks += 1

        # 2. Additive utility => identical zero SII
        marg = [Fraction(k + 2, 3) for k in range(n)]
        v_add = lambda S, m=marg: sum(m[k] for k in S)
        # 3. Pairwise synergy game v_quad(S) = sum_{a<b in S} w_{ab}
        w_pair = {(a, b): Fraction((a + 1) * (b + 2), 5) for a in range(n) for b in range(a + 1, n)}
        v_quad = lambda S, wp=w_pair: sum(v for (a, b), v in wp.items() if a in S and b in S)
        # 4. General nonlinear cubic bonus game for N <= 5
        v_full = lambda S, va=v_add, vq=v_quad: va(S) + vq(S) + (Fraction(7, 4) if {0, 1, n - 1}.issubset(S) else Fraction(0, 1))

        for i in range(n):
            for j in range(i + 1, n):
                assert compute_sii_pair(n, v_add, i, j) == 0
                assert compute_sii_pair(n, v_quad, i, j) == w_pair[(i, j)]
                # Symmetry I^{SII}({i,j}) == I^{SII}({j,i})
                assert compute_sii_pair(n, v_full, i, j) == compute_sii_pair(n, v_full, j, i)
                # Linearity I^{v1+v2} = I^{v1} + I^{v2}
                v_sum = lambda S, v1=v_add, v2=v_quad: v1(S) + v2(S)
                assert compute_sii_pair(n, v_sum, i, j) == compute_sii_pair(n, v_add, i, j) + compute_sii_pair(n, v_quad, i, j)
                checks += 4
    return checks


def check_coalition_aggregation():
    checks = 0
    theta_t = [Fraction(1, 2), Fraction(-3, 4), Fraction(5, 8)]
    counts = [10, 25, 15, 30]
    deltas = [
        [Fraction(1, 5), Fraction(-1, 10), Fraction(2, 5)],
        [Fraction(-2, 5), Fraction(3, 10), Fraction(1, 5)],
        [Fraction(1, 2), Fraction(1, 4), Fraction(-1, 4)],
        [Fraction(0, 1), Fraction(1, 5), Fraction(3, 10)],
    ]
    n = len(counts)
    # Global weighted update equals S=[n] coalition model
    tot_n = sum(counts)
    theta_global = [
        theta_t[d] + sum(counts[i] * deltas[i][d] for i in range(n)) / tot_n
        for d in range(3)
    ]
    # Verify convexity bounds: each coordinate delta of theta_S - theta_t lies in [min delta_i, max delta_i]
    for mask in range(1, 1 << n):
        S = [i for i in range(n) if (mask >> i) & 1]
        n_S = sum(counts[i] for i in S)
        theta_S = [
            theta_t[d] + sum(counts[i] * deltas[i][d] for i in S) / n_S
            for d in range(3)
        ]
        for d in range(3):
            diff = theta_S[d] - theta_t[d]
            lo = min(deltas[i][d] for i in S)
            hi = max(deltas[i][d] for i in S)
            assert lo <= diff <= hi
            checks += 1
        if len(S) == n:
            assert theta_S == theta_global
            checks += 1
    return checks


def main():
    c1 = check_sii_exact_laws()
    c2 = check_coalition_aggregation()
    total = c1 + c2
    payload = f"2612.10914|c1={c1}|c2={c2}|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
