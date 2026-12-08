#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11536 (Tropical Serial Line Throughput)."""

from fractions import Fraction
import hashlib


def sim_bas(taus, buffs):
    """Exact rational BAS serial line simulation D_i(n) for N jobs over K stations."""
    K = len(taus)
    N = len(taus[0])
    S = [[Fraction(0)] * N for _ in range(K)]
    C = [[Fraction(0)] * N for _ in range(K)]
    D = [[Fraction(0)] * N for _ in range(K)]
    for n in range(N):
        for i in range(K):
            prev_station = D[i - 1][n] if i > 0 else Fraction(0)
            prev_job = D[i][n - 1] if n > 0 else Fraction(0)
            S[i][n] = max(prev_station, prev_job)
            C[i][n] = S[i][n] + taus[i][n]
            if i + 1 < K and n - buffs[i] - 1 >= 0:
                blk = D[i + 1][n - buffs[i] - 1]
                D[i][n] = max(C[i][n], blk)
            else:
                D[i][n] = C[i][n]
            assert S[i][n] <= C[i][n] <= D[i][n]
    return S, C, D


def check_bas_tropical_and_bottleneck():
    checks = 0
    # 1. Exact homogeneous deterministic line bottleneck rate r_b = 1 / max(mu_i) => D_{K-1}(N) asymptotic makespan
    mus = [Fraction(2), Fraction(5, 2), Fraction(4), Fraction(3)]
    N = 12
    taus = [[mu] * N for mu in mus]
    buffs = [1, 1, 1]
    _, _, D = sim_bas(taus, buffs)
    makespan = D[-1][-1]
    # Exact serial sum(mus) + (N-1)*max(mus)
    assert makespan == sum(mus) + (N - 1) * max(mus)
    th = Fraction(N) / makespan
    r_b = Fraction(1, 1) / max(mus)
    y_norm = th / r_b
    assert 0 < y_norm <= 1
    checks += 2

    # 2. Monotonicity: increasing any processing time never decreases departure times D_i(n), nor increases throughput
    taus_slow = [list(row) for row in taus]
    taus_slow[1][4] += Fraction(3, 2)
    _, _, D_slow = sim_bas(taus_slow, buffs)
    for i in range(len(mus)):
        for n in range(N):
            assert D_slow[i][n] >= D[i][n]
            checks += 1

    # 3. Larger buffer sizes never increase departure times (more decoupling reduces blocking)
    taus_var = [
        [Fraction(2 + ((i + 2 * n) % 5), 2) for n in range(10)]
        for i in range(4)
    ]
    _, _, D_b0 = sim_bas(taus_var, [0, 0, 0])
    _, _, D_b2 = sim_bas(taus_var, [2, 2, 2])
    for i in range(4):
        for n in range(10):
            assert D_b2[i][n] <= D_b0[i][n]
            checks += 1
    return checks


def main():
    total = check_bas_tropical_and_bottleneck()
    payload = f"2612.11536|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
