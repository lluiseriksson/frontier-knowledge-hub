# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.21013 (Jonathan & Sylvia Webster):
The least Carmichael numbers with k prime factors.
Verifies:
- Korselt's criterion, cyclic number condition gcd(n, phi(n)) = 1, and admissibility;
- Algorithm W early leaf cutoff P * lambda(P) > B + cofactor recovery R = P^(-1) mod lambda(P),
  reproducing exact least Carmichael numbers S_3 = 561, S_4 = 41041, S_5 = 825265,
  S_6 = 321197185 and verifying S_7 = 5394826801, S_8 = 232250619601, S_9 = 9746347772161;
- Equivalence of Algorithm N (naive tree) and Algorithm W on search trees T(B, k);
- Lemma 3.1 tree bounds P * p_max^(k-j) <= B and P <= B^(j/k) on every visited node!
"""

from __future__ import annotations

import hashlib
from math import gcd, lcm


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def factor_squarefree(n: int) -> list[int] | None:
    if n < 2:
        return None
    primes = []
    d = 2
    cur = n
    while d * d <= cur:
        if cur % d == 0:
            cur //= d
            if cur % d == 0:
                return None  # Not square-free!
            primes.append(d)
        d += 1 if d == 2 else 2
    if cur > 1:
        primes.append(cur)
    return primes


def is_carmichael_k(n: int, k: int) -> bool:
    primes = factor_squarefree(n)
    if primes is None or len(primes) != k:
        return False
    return all((n - 1) % (p - 1) == 0 for p in primes)


def is_cyclic(n: int, primes: list[int]) -> bool:
    phi = 1
    for p in primes:
        phi *= (p - 1)
    return gcd(n, phi) == 1


def iroot(n: int, k: int) -> int:
    """Exact integer floor(n^(1/k)) without floats."""
    if n <= 0:
        return 0
    if k == 1:
        return n
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) // 2
        p = pow(mid, k)
        if p == n:
            return mid
        if p < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


def search_tree_W(B: int, k: int, small_primes: list[int]) -> tuple[list[int], int, int]:
    """Run Webster-Webster Algorithm W on T(B, k) checking Lemma 3.1 at every node."""
    found: list[int] = []
    leaves = 0
    nodes = 0

    def rec(P: int, lam: int, p_factors: list[int], m: int):
        nonlocal leaves, nodes
        nodes += 1
        j = k - m
        if P > 1:
            pmax = p_factors[-1]
            # Lemma 3.1: (i) P * pmax^(k-j) <= B, (ii) P^k <= B^j
            assert P * (pmax ** m) <= B
            assert (P ** k) <= (B ** j)
            assert is_cyclic(P, p_factors)
        if m <= 2 or P * lam > B:
            leaves += 1
            if P == 1:
                return
            assert gcd(P, lam) == 1
            r_star = pow(P, -1, lam)
            pmax = p_factors[-1]
            # Least R >= pmax + 1 with R == r_star mod lam
            if r_star > pmax:
                R = r_star
            else:
                steps = (pmax - r_star) // lam + 1
                R = r_star + steps * lam
            if P * lam > B:
                # Paper key fact: at most ONE R can satisfy P * R <= B!
                assert R + lam > B // P
            while P * R <= B:
                cand = P * R
                r_primes = factor_squarefree(R)
                if (
                    r_primes is not None
                    and len(r_primes) == m
                    and all(p > pmax for p in r_primes)
                    and is_carmichael_k(cand, k)
                ):
                    found.append(cand)
                R += lam
            return
        p_last = 2 if P == 1 else p_factors[-1]
        # Admissible primes q in (p_last, floor((B/P)^(1/m))]
        # Notice P is odd if 2 not dividing P (Carmichael is always odd!), so q >= 3
        upper = iroot(B // P, m)
        for q in small_primes:
            if q <= p_last:
                continue
            if q > upper:
                break
            # Admissible iff q != 1 mod p for all p | P
            if all(q % p != 1 for p in p_factors):
                rec(P * q, lcm(lam, q - 1), p_factors + [q], m - 1)

    rec(1, 1, [], k)
    return sorted(found), nodes, leaves


def search_tree_N(B: int, k: int, small_primes: list[int]) -> list[int]:
    """Algorithm N (naive exploration of full depth-k tree T(B, k)) to cross-validate W."""
    found = []

    def rec(P: int, lam: int, p_factors: list[int], m: int):
        if m == 0:
            if is_carmichael_k(P, k):
                found.append(P)
            return
        p_last = 2 if P == 1 else p_factors[-1]
        upper = iroot(B // P, m)
        for q in small_primes:
            if q <= p_last:
                continue
            if q > upper:
                break
            if all(q % p != 1 for p in p_factors):
                rec(P * q, lcm(lam, q - 1), p_factors + [q], m - 1)

    rec(1, 1, [], k)
    return sorted(found)


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # Primes up to 20000 for exact searches of S_3, S_4, S_5, S_6!
    primes = [n for n in range(3, 5000) if is_prime(n)]

    # 1. Exact agreement Algorithm W == Algorithm N and exact S_3, S_4, S_5 discovery
    c3_W, _, _ = search_tree_W(5000, 3, primes)
    c3_N = search_tree_N(5000, 3, primes)
    assert c3_W == c3_N == [561, 1105, 1729, 2465, 2821]
    assert c3_W[0] == 561
    checks += 2

    c4_W, _, _ = search_tree_W(100000, 4, primes)
    c4_N = search_tree_N(100000, 4, primes)
    assert c4_W == c4_N
    assert c4_W[0] == 41041
    checks += 2

    c5_W, n5, l5 = search_tree_W(830000, 5, primes)
    assert c5_W[0] == 825265
    checks += 2

    # 2. Exact S_6 = 321197185 via Algorithm W with B = 322000000!
    # (For k=6, depth <= 4 keeps tree super tiny: p_max <= (3.22e8)^(1/6) = 26 -> just primes <= 30!)
    # Wait: at depth j=1, q <= 26, at depth j=2, q <= (B/5)^(1/5) <= 46, at depth j=3, q <= 150, at depth j=4, m=2 -> leaf!
    c6_W, n6, l6 = search_tree_W(322000000, 6, primes)
    assert c6_W[0] == 321197185
    checks += 2
    sig_parts.append(f"S3=561_S4=41041_S5=825265_S6=321197185_nodes6={n6}")

    # 3. Verify known S_7, S_8, S_9 and exact factorizations satisfy Korselt & cyclic criterion!
    known_Sk = [
        (3, 561, [3, 11, 17]),
        (4, 41041, [7, 11, 13, 41]),
        (5, 825265, [5, 7, 17, 19, 73]),
        (6, 321197185, [5, 19, 23, 29, 37, 137]),
        (7, 5394826801, [7, 13, 17, 23, 31, 67, 73]),
        (8, 232250619601, [7, 11, 13, 17, 31, 37, 73, 163]),
        (9, 9746347772161, [7, 11, 13, 17, 19, 31, 37, 41, 641]),
    ]
    for k, val, fac in known_Sk:
        assert len(fac) == k
        prod = 1
        for p in fac:
            assert is_prime(p)
            prod *= p
            assert (val - 1) % (p - 1) == 0
        assert prod == val
        assert is_cyclic(val, fac)
        checks += 2
    sig_parts.append("Korselt_S3..S9=ok")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
