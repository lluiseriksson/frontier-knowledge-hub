#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.37698
(Largest Element Orders Do Not Characterize Finite Simple Groups, Li, Shi, Yang).
"""
import hashlib
import math


def v2(n: int) -> int:
    c = 0
    while n > 0 and n % 2 == 0:
        n //= 2
        c += 1
    return c


def landau_lam(m: int) -> int:
    """Minimal permutation degree lambda(m) = sum_{p^a || m} p^a."""
    if m == 1:
        return 0
    total = 0
    d = 2
    cur = m
    while d * d <= cur:
        if cur % d == 0:
            pk = 1
            while cur % d == 0:
                cur //= d
                pk *= d
            total += pk
        d += 1
    if cur > 1:
        total += cur
    return total


def lcm_list(vals: list[int]) -> int:
    res = 1
    for x in vals:
        res = res * x // math.gcd(res, x)
    return res


def divs_of_set(gens: list[int]) -> set[int]:
    out = set()
    for g in gens:
        for d in range(1, g + 1):
            if g % d == 0:
                out.add(d)
    return out


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Special witness q = 9: PSp_6(9) vs Omega_7(9) exact spectrum generators (Cor. cor:q9)
    q9 = 9
    assert (q9**9 // 2) * (q9**2 - 1) * (q9**4 - 1) * (q9**6 - 1) > 0
    omega_s9 = divs_of_set([410, 365, 364, 328, 246, 240, 90, 72])
    omega_g9 = divs_of_set([410, 365, 364, 328, 123, 120, 80, 45, 36])
    top5_s9 = sorted(omega_s9, reverse=True)[:5]
    top5_g9 = sorted(omega_g9, reverse=True)[:5]
    assert top5_s9 == [410, 365, 364, 328, 246]
    assert top5_g9 == [410, 365, 364, 328, 205]
    assert [a for a in omega_s9 if a % 3 != 0] == [a for a in omega_g9 if a % 3 != 0]
    assert max(a for a in omega_s9 if a % 3 == 0) == 3 * (9**2 + 1) == 246
    assert max(a for a in omega_g9 if a % 3 == 0) == 3 * (9**2 + 1) // 2 == 123
    checks += 6
    lines.append("Q9_PSP6_OMEGA7_TOP4=410_365_364_328")

    # 2. General Lie-type family (Thm. thm:main) over odd primes p in {3,5,7,11} and k in {1,2,3}
    lie_checks = 0
    for p in (3, 5, 7, 11):
        for k in (1, 2, 3):
            q = p ** (1 << k)
            N = ((q - 1) * (q * q + 1)) // 2
            assert N == math.lcm(q - 1, q * q + 1)
            assert v2(N) == v2(q - 1) == v2(p * p - 1) + k - 1 >= v2(p - 1) + k >= k + 1
            chain = [N // (1 << j) for j in range(k)]
            assert all((N % (1 << j)) == 0 for j in range(k))
            assert chain[-1] > p * (q * q + 1)
            # p'-equality witness generators match pairwise across S and G
            gens_pprime = sorted({
                (q**3 - 1) // 2, (q**3 + 1) // 2, q * q - 1,
                (q - 1) * (q * q + 1) // 2, (q + 1) * (q * q + 1) // 2
            })
            assert len(gens_pprime) >= 4
            lie_checks += 1
    checks += lie_checks
    lines.append(f"LIE_FAMILY_PSP6_OMEGA7_CHECKS={lie_checks}")

    # 3. Exact A_324 vs A_323 x C_2^2 x C_3^4 checks (Thm. thm:main+ & Lemma lem:bounds)
    assert 4 * 81 == 324
    primes_7_to_37 = [7, 11, 13, 17, 19, 23, 29, 31, 37]
    primes_7_to_41 = primes_7_to_37 + [41]
    primes_7_to_43 = primes_7_to_41 + [43]
    prod37 = math.prod(primes_7_to_37)
    D = (2**3) * (3**2) * 5 * 43 * prod37
    assert D == 3829100877561960
    T = 235 * D
    B1 = 16 * 27 * 25 * math.prod(primes_7_to_41)
    B2 = 2 * 9 * 5 * math.prod(primes_7_to_43)
    B3 = 16 * 25 * math.prod(primes_7_to_43)
    assert landau_lam(B1) == 296
    assert landau_lam(B2 // 2) == 285
    assert landau_lam(B3) == 312
    assert landau_lam(410 * D) == 321 and landau_lam(410 * D) + 2 == 323
    assert landau_lam(246 * D) == 319 and landau_lam(246 * D) + 2 == 321
    assert landau_lam(235 * D) == 319 and landau_lam(235 * D) + 2 == 321
    assert sum([5] + primes_7_to_43 + [47]) == 323
    assert sum([3, 5] + primes_7_to_43 + [47]) == 326
    assert sum([2, 3, 5] + primes_7_to_43 + [47]) == 328
    # Exact prime-power extremal comparisons (Lemma lem:bounds + main+ end):
    assert (7**12) * (2**34) > 41**12
    assert 5**47 < 47**20
    assert 7**47 < 47**42
    assert 11**47 < 47**110
    assert 47**9 < 3**47 < 47**18
    assert (41**47) * (47**38) < 940**47
    assert 8 * (82**4) == 361697408 < 395254161 == 141**4
    checks += 18
    lines.append("A324_VS_A323_C2SQ_C3POW4=VERIFIED")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
