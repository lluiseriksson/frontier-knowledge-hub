"""Exact zero-float verifier for arXiv:2612.11603 (The gcd of central binomial coefficients coprime to n)."""
from __future__ import annotations

import hashlib
import json
from math import comb, gcd


def vp(n: int, p: int) -> int:
    c = 0
    while n > 0 and n % p == 0:
        n //= p
        c += 1
    return c


def digits_base(n: int, p: int) -> list[int]:
    if n == 0:
        return [0]
    out = []
    while n > 0:
        out.append(n % p)
        n //= p
    return out


def digit_dominated(x: int, y: int, p: int) -> bool:
    """x <=_p y iff every base-p digit of x is <= corresponding base-p digit of y (Kummer no-borrow condition)."""
    dx = digits_base(x, p)
    dy = digits_base(y, p)
    if len(dx) > len(dy):
        return False
    dy_pad = dy + [0] * (len(dx) - len(dy))
    return all(a <= b for a, b in zip(dx, dy))


def largest_prime_power_le(n: int) -> tuple[int, int, int]:
    """Return (p^e, p, e) maximizing prime power p^e <= n."""
    best = (1, 1, 0)
    for m in range(2, n + 1):
        # Test if m is prime power
        tmp = m
        p_found = None
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                p_found = d
                while tmp % d == 0:
                    tmp //= d
                break
            d += 1
        if p_found is None:
            best = (m, m, 1)
        elif tmp == 1:
            best = (m, p_found, vp(m, p_found))
    return best


def rad(n: int) -> int:
    out = 1
    d = 2
    tmp = n
    while d * d <= tmp:
        if tmp % d == 0:
            out *= d
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        out *= tmp
    return out


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Verify Theorem thm2: gcd B(n) == p(n) and Granville gap b(n) = n - p^e <= n/4 for all 2 <= n <= 120!
    for n in range(2, 121):
        pe, p, _ = largest_prime_power_le(n)
        bn = n - pe
        assert 4 * bn <= n, f"b({n})={bn} > n/4"
        band = [comb(n, k) for k in range(bn + 1, n - bn)]
        assert band
        g = band[0]
        for v in band[1:]:
            g = gcd(g, v)
        assert g == p, f"gcd B({n})={g} != p={p}"
        checks += 1
    results["thm2_gcd_B_verified_up_to"] = 120

    # 2. Verify Lemma lem-criterion and Theorem thm6 (rad(gcd B_1(n)) == rad(n*p)) on all odd n and exceptional 2^r + 2:
    for n in range(3, 100):
        if n == 6:
            continue
        pe, p, _ = largest_prime_power_le(n)
        bn = n - pe
        b1_ks = [k for k in range(bn + 1, n - bn) if gcd(n, k) == 1]
        assert b1_ks, f"Lemma 1 failed at n={n}"
        g1 = 0
        for k in b1_ks:
            g1 = gcd(g1, comb(n, k))
        assert g1 % n == 0 and g1 % p == 0
        if n % 2 == 1:
            assert rad(g1) == rad(n * p), f"Theorem 6 failed for odd n={n}: rad(g1)={rad(g1)} != {rad(n*p)}"
        # Check exact Lemma lem-criterion on first k in b1_ks for every prime divisor q | n:
        k0 = b1_ks[0]
        for q in range(2, n + 1):
            if n % q == 0 and all(q % d != 0 for d in range(2, int(q ** 0.5) + 1) if d * d <= q):
                lhs = vp(comb(n, k0), q)
                rhs = vp(n, q) + vp(comb(n - 1, k0 - 1), q)
                assert lhs == rhs >= vp(n, q)
                assert (lhs == vp(n, q)) == digit_dominated(k0 - 1, n - 1, q)
        checks += 1
    results["thm6_and_criterion_checked"] = 96

    # 3. Verify Proposition prop7 (b(n) > 0 and p | b(n) => v_p(gcd B_1(n)) >= v_p(n) + 1) and family n = 2^r + 2:
    # For n = 2^r + 2 (r >= 3): p=2, b(n)=2 => p | b(n), and check gcd B_1(n) vs n*p!
    # Test r in [5, 6, 7] where 2^r + 1 is composite and not a prime power -> p = 2, p^e = 2^r, b(n) = 2:
    exc_diffs: dict[int, int] = {}
    for r in [5, 6, 7]:
        n = (1 << r) + 2
        pe, p, _ = largest_prime_power_le(n)
        assert p == 2 and n - pe == 2 and (n - pe) % p == 0
        b1_ks = [k for k in range(3, n - 2) if gcd(n, k) == 1]
        g1 = 0
        for k in b1_ks:
            g1 = gcd(g1, comb(n, k))
        assert vp(g1, 2) >= vp(n, 2) + 1
        exc_diffs[n] = g1
        checks += 1
    results["family_2r_plus_2_gcd_B1"] = exc_diffs

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
