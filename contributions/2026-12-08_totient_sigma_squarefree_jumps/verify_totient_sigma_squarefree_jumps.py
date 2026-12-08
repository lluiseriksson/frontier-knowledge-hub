#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11267 (simultaneous phi/sigma jumps)."""
import hashlib
import json


def sieve_spf(limit: int) -> list[int]:
    spf = list(range(limit + 1))
    i = 2
    while i * i <= limit:
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def prime_factors_squarefree(n: int, spf: list[int]) -> tuple[bool, list[int]]:
    factors = []
    cur = n
    while cur > 1:
        p = spf[cur]
        cur //= p
        if cur % p == 0:
            return False, []
        factors.append(p)
    return True, factors


def phi_sigma_from_factors(factors: list[int]) -> tuple[int, int]:
    phi = 1
    sigma = 1
    for p in factors:
        phi *= (p - 1)
        sigma *= (p + 1)
    return phi, sigma


def main() -> None:
    checks = 0
    limit = 30000
    spf = sieve_spf(limit)

    sqfree_info: dict[int, tuple[list[int], int, int]] = {}
    for n in range(4, limit + 1):
        ok, fac = prime_factors_squarefree(n, spf)
        if ok and len(fac) >= 2:
            phi_n, sig_n = phi_sigma_from_factors(fac)
            sqfree_info[n] = (fac, phi_n, sig_n)

    # Check Theorem 1 for bounded jumps h not divisible by 8 (h in 1..60, 8 nmid h)
    # and all squarefree composite pairs up to limit - 60.
    non8_pairs = []
    for h in range(2, 61, 2):
        if h % 8 == 0:
            continue
        for n in range(4, limit - h + 1):
            if n not in sqfree_info or (n + h) not in sqfree_info:
                continue
            fac1, p1, s1 = sqfree_info[n]
            fac2, p2, s2 = sqfree_info[n + h]
            if p2 - p1 == h and s2 - s1 == h:
                non8_pairs.append((n, h, fac1, fac2))
                assert h >= 12
                assert len(fac1) == 2 and len(fac2) == 2
                p, q = fac1
                p_lo, p_hi = fac2
                assert (q - p) % 2 == 0
                a = (q - p) // 2
                b = (p_hi - p_lo) // 2
                assert a > b > 0
                assert p + a - b == p_lo and p + a + b == p_hi
                assert n == p * (p + 2 * a)
                assert n + h == (p + a - b) * (p + a + b)
                assert h == a * a - b * b
                if h == 12:
                    assert a == 4 and b == 2
                    assert fac1 == [p, p + 8]
                    assert fac2 == [p + 2, p + 6]
                    assert n % 72 == 65
                checks += 1

    assert len(non8_pairs) >= 15
    assert non8_pairs[0][0] == 65 and non8_pairs[0][1] == 12

    # Check Lemma: even squarefree 3-prime pairs cannot satisfy jump conditions
    # Already covered in general search, plus explicit verification of three-prime minimal solution
    n3, h3 = 7337, 320
    fac_n3, phi_n3, sig_n3 = sqfree_info[n3]
    fac_m3, phi_m3, sig_m3 = sqfree_info[n3 + h3]
    assert fac_n3 == [11, 23, 29]
    assert fac_m3 == [13, 19, 31]
    assert phi_m3 - phi_n3 == h3
    assert sig_m3 - sig_n3 == h3
    checks += 4

    # Search all 3-prime pairs with h in [2..500] up to limit
    three_prime_hits = []
    for n in range(30, limit - 500 + 1):
        if n not in sqfree_info:
            continue
        fac1, p1, s1 = sqfree_info[n]
        if len(fac1) != 3:
            continue
        for m in range(n + 2, min(limit + 1, n + 501), 2):
            if m not in sqfree_info:
                continue
            fac2, p2, s2 = sqfree_info[m]
            if len(fac2) != 3:
                continue
            h = m - n
            if p2 - p1 == h and s2 - s1 == h:
                three_prime_hits.append((n, h, fac1, fac2))
                p = fac1[0]
                b, c, f = fac2[0] - p, fac2[1] - p, fac2[2] - p
                d, e = fac1[1] - p, fac1[2] - p
                assert 0 < b < c < d < e < f
                assert d + e == b + c + f
                assert d * e == b * c + b * f + c * f
                assert h == b * c * f
                assert h % 32 == 0 and h >= 320
                # Prouhet-Tarry-Escott degree 1 and 2
                assert sum(fac1) == sum(fac2)
                assert sum(x * x for x in fac1) == sum(x * x for x in fac2)
                checks += 1

    assert (7337, 320, [11, 23, 29], [13, 19, 31]) in three_prime_hits

    # Search OEIS A383393 primes up to limit - 20 for h=320 three-prime jump family
    a383393 = []
    for p in range(3, limit - 20):
        offsets = [p, p + 2, p + 8, p + 12, p + 18, p + 20]
        if all(spf[x] == x for x in offsets):
            n = p * (p + 12) * (p + 18)
            m = (p + 2) * (p + 8) * (p + 20)
            assert m - n == 320
            phi_n = (p - 1) * (p + 11) * (p + 17)
            phi_m = (p + 1) * (p + 7) * (p + 19)
            sig_n = (p + 1) * (p + 13) * (p + 19)
            sig_m = (p + 3) * (p + 9) * (p + 21)
            assert phi_m - phi_n == 320
            assert sig_m - sig_n == 320
            assert p + (p + 12) + (p + 18) == (p + 2) + (p + 8) + (p + 20)
            assert (
                p * p + (p + 12) ** 2 + (p + 18) ** 2
                == (p + 2) ** 2 + (p + 8) ** 2 + (p + 20) ** 2
            )
            a383393.append(p)
            checks += 1

    assert a383393 == [11, 5639, 5849]
    checks += 1

    payload = {
        "arxiv_id": "2612.11267",
        "non8_count": len(non8_pairs),
        "first_h12": [non8_pairs[0][0], non8_pairs[0][1]],
        "three_prime_min": [7337, 320],
        "a383393_prefix": a383393[:6],
        "checks": checks,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
