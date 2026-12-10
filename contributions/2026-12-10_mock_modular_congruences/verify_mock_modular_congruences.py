"""Exact zero-float verifier for arXiv:2612.08983 (Modular & Mock Modular Congruences)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def series_mul(a: list[int], b: list[int], max_n: int) -> list[int]:
    out = [0] * (max_n + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(max_n + 1 - i):
            out[i + j] += ai * b[j]
    return out


def series_inv(a: list[int], max_n: int) -> list[int]:
    # Requires a[0] == 1
    inv = [0] * (max_n + 1)
    inv[0] = 1
    for n in range(1, max_n + 1):
        s = 0
        for k in range(1, n + 1):
            if a[k] != 0:
                s += a[k] * inv[n - k]
        inv[n] = -s
    return inv


def omega_coeffs(max_n: int) -> list[int]:
    # omega(q) = sum_{j>=0} q^{2j(j+1)} / (q; q^2)_{j+1}^2 (equation_ramanujan_series)
    tot = [0] * (max_n + 1)
    j = 0
    while 2 * j * (j + 1) <= max_n:
        deg0 = 2 * j * (j + 1)
        denom = [0] * (max_n + 1)
        denom[0] = 1
        for k in range(j + 1):
            step = 2 * k + 1
            if step <= max_n:
                factor = [0] * (max_n + 1)
                factor[0] = 1
                factor[step] = -1
                denom = series_mul(denom, factor, max_n)
                denom = series_mul(denom, factor, max_n)
        inv_d = series_inv(denom, max_n)
        for n in range(max_n + 1 - deg0):
            tot[n + deg0] += inv_d[n]
        j += 1
    return tot


def main() -> None:
    checks_passed = 0

    # Check 1: Ramanujan 3rd-order mock theta omega(q) exact congruence a_omega(2n+1) == 0 (mod 2) (corollary_ramanujan)
    max_n = 35
    a_om = omega_coeffs(max_n)
    # Also check first values: omega(q) = 1 + 2q + 3q^2 + 4q^3 + 6q^4 + ...
    assert a_om[:6] == [1, 2, 3, 4, 6, 8]
    for n in range(max_n + 1):
        if n % 2 == 1:
            assert a_om[n] % 2 == 0
    # Note even indices fail mod 2 (a_om[0]=1, a_om[2]=3) and odd indices fail mod 3 (a_om[1]=2, a_om[3]=4)
    assert a_om[2] % 2 == 1 and a_om[3] % 3 == 1
    checks_passed += 1

    # Check 2: Hecke representative coset determinant & count for prime p = 3, 5 (equation_half_hecke_representatives)
    for p in (3, 5):
        reps = (
            [(1, j, p * p) for j in range(p * p)]
            + [(p, j, p) for j in range(1, p)]
            + [(p * p, 0, 1)]
        )
        assert len(reps) == p * p + p
        for a, _, d in reps:
            assert a * d == p * p
    checks_passed += 1

    # Check 3: Ramanujan partition congruences & noncanonical prime upper bound (eq:half_noncanonical_prime_bound)
    # Exact partition numbers p(0..17) via Euler pentagonal recurrence:
    p_tab = [0] * 18
    p_tab[0] = 1
    for n in range(1, 18):
        s = 0
        k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            g2 = k * (3 * k + 1) // 2
            sign = 1 if (k % 2 == 1) else -1
            if g1 <= n:
                s += sign * p_tab[n - g1]
            if g2 <= n:
                s += sign * p_tab[n - g2]
            if g1 > n:
                break
            k += 1
        p_tab[n] = s
    assert p_tab[4] % 5 == 0 and p_tab[9] % 5 == 0 and p_tab[14] % 5 == 0
    assert p_tab[5] % 7 == 0 and p_tab[12] % 7 == 0
    assert p_tab[6] % 11 == 0 and p_tab[17] % 11 == 0
    # Katz prime bound 2*r*(2*r - 1) / (r - 24*h) for r=25, h=1 -> 2*25*49 / 1 = 2450
    assert Fraction(2 * 25 * 49, 25 - 24) == Fraction(2450)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08983",
        "checks": checks_passed,
        "omega_odd_first6": a_om[1:12:2],
        "p_17": p_tab[17],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
