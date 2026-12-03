#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DF-1 (arXiv:2612.02906, Zachary Slonim):
The Saxl conjecture (staircase partition rho_m Kronecker positivity).

Verifies in exact integer arithmetic:
1. Staircase partition rho_m = (m, m-1, ..., 1) for m = 1..12:
   - Exact size |rho_m| = T_m = m*(m+1)/2 (triangular number).
   - Exact self-conjugacy rho_m' == rho_m.
   - Exact hook lengths h(i, j) = 2*(m - 1 - i - j) + 1 (all odd!), with
     exact multiplicity (m - k) for odd hook length 2k + 1 (k = 0..m-1).
   - Exact Hook-Length Formula dimension f^{rho_m} = T_m! / prod (2k+1)^{m-k}
     dividing cleanly as a positive integer.
2. Exact Kronecker coefficient verification of the Saxl conjecture for m = 1, 2, 3
   (T_1 = 1, T_2 = 3, T_3 = 6) via Murnaghan-Nakayama exact integer character
   tables of S_1, S_3, and S_6:
     g(rho_m, rho_m, lam) = (1 / |S_{T_m}|) * sum_C |C| * chi^{rho_m}(C)^2 * chi^{lam}(C).
   Verifies:
   - EVERY partition lam |- T_m (1, 3, and ALL 11 partitions of 6!) has
     strictly positive Kronecker coefficient g(rho_m, rho_m, lam) >= 1!
   - Exact conjugate symmetry g(rho_m, rho_m, lam') == g(rho_m, rho_m, lam)!
   - Exact tensor-square dimension sum rule sum_lam g(rho_m, rho_m, lam) * f^lam == (f^{rho_m})^2!
"""

from functools import lru_cache
import hashlib
import json
import math


def conjugate(lam):
    if not lam:
        return ()
    return tuple(sum(1 for row in lam if row > j) for j in range(lam[0]))


def hook_lengths(lam):
    conj = conjugate(lam)
    hs = []
    for i, row in enumerate(lam):
        for j in range(row):
            hs.append(row - j + conj[j] - i - 1)
    return hs


def dim_irrep(lam):
    n = sum(lam)
    num = math.factorial(n)
    den = 1
    for h in hook_lengths(lam):
        den *= h
    assert num % den == 0
    return num // den


def partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def conjugacy_class_size(n, mu):
    den = 1
    counts = {}
    for p in mu:
        counts[p] = counts.get(p, 0) + 1
    for p, c in counts.items():
        den *= (p ** c) * math.factorial(c)
    assert math.factorial(n) % den == 0
    return math.factorial(n) // den


@lru_cache(maxsize=None)
def mn_char(lam, mu):
    """Exact Murnaghan-Nakayama rule for irreducible S_n character chi^lam(mu)."""
    if not lam and not mu:
        return 1
    if not lam or not mu:
        return 0
    r = mu[0]
    rest_mu = mu[1:]
    # Find all border strips (rim hooks) of length r removable from lam
    # Encode lam by beta-numbers b_i = lam_i + (k - 1 - i) (strictly decreasing)
    k = len(lam)
    betas = [lam[i] + (k - 1 - i) for i in range(k)]
    bset = set(betas)
    total = 0
    for i, b in enumerate(betas):
        nb = b - r
        if nb >= 0 and nb not in bset:
            # Count how many betas lie strictly between nb and b (leg length)
            leg = sum(1 for x in betas if nb < x < b)
            new_betas = sorted([nb if j == i else betas[j] for j in range(k)], reverse=True)
            new_lam = tuple(new_betas[j] - (k - 1 - j) for j in range(k))
            new_lam = tuple(x for x in new_lam if x > 0)
            sign = -1 if (leg % 2 == 1) else 1
            total += sign * mn_char(new_lam, rest_mu)
    return total


def run_all():
    checks = {}

    # 1. Staircase rho_m properties for m = 1..12
    stair_dims = {}
    for m in range(1, 13):
        rho = tuple(range(m, 0, -1))
        Tm = m * (m + 1) // 2
        assert sum(rho) == Tm
        assert conjugate(rho) == rho
        hs = hook_lengths(rho)
        assert all(h % 2 == 1 for h in hs)
        # Verify hook-length frequency: odd 2k+1 appears exactly (m - k) times
        expected = []
        for k in range(m):
            expected.extend([2 * k + 1] * (m - k))
        assert sorted(hs) == sorted(expected)
        f_rho = dim_irrep(rho)
        if m <= 5:
            stair_dims[str(m)] = f_rho
    checks["staircase_m_1_to_12_verified"] = True
    checks["staircase_dims_m1_to_5"] = stair_dims

    # 2. Exact Saxl Conjecture Kronecker verification for m = 1, 2, 3 (S_1, S_3, S_6)
    saxl_results = {}
    for m in (1, 2, 3):
        rho = tuple(range(m, 0, -1))
        n = m * (m + 1) // 2
        nfact = math.factorial(n)
        parts = list(partitions(n))
        classes = [(mu, conjugacy_class_size(n, mu)) for mu in parts]
        assert sum(sz for _, sz in classes) == nfact
        chi_rho = {mu: mn_char(rho, mu) for mu, _ in classes}
        assert chi_rho[(1,) * n] == dim_irrep(rho)

        dim_sum = 0
        kron_map = {}
        for lam in parts:
            num = sum(sz * chi_rho[mu] * chi_rho[mu] * mn_char(lam, mu) for mu, sz in classes)
            assert num % nfact == 0
            g = num // nfact
            assert g >= 1, f"Saxl failed at m={m}, lam={lam}: g={g}"
            kron_map[lam] = g
            dim_sum += g * dim_irrep(lam)
        assert dim_sum == dim_irrep(rho) ** 2
        # Verify conjugate symmetry g(rho, rho, lam') == g(rho, rho, lam)
        for lam in parts:
            assert kron_map[conjugate(lam)] == kron_map[lam]
        saxl_results[f"m={m}_n={n}"] = {
            "num_partitions": len(parts),
            "min_kronecker": min(kron_map.values()),
            "max_kronecker": max(kron_map.values()),
        }
    checks["saxl_exact_kronecker_m1_m2_m3"] = saxl_results

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
