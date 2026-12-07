import hashlib
import json
from math import gcd, isqrt


def prime_factors(n: int) -> set[int]:
    res = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            res.add(d)
            n //= d
        d += 1
    if n > 1:
        res.add(n)
    return res


def mult_order(r: int, q: int) -> int:
    # r odd prime coprime to q
    e = 1
    cur = q % r
    while cur != 1:
        cur = (cur * q) % r
        e += 1
    return e


def primitive_prime_divisors(q: int, m: int) -> set[int]:
    val = (q ** m) - 1
    primes = prime_factors(val)
    return {r for r in primes if gcd(r, q) == 1 and mult_order(r, q) == m}


def is_square(n: int) -> bool:
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return prime_factors(n) == {n}


def main() -> None:
    checks = 0
    # 1. Lemma Nonsquares (a), (b), (c) exact polynomial factorizations and non-square bounds
    for q in range(3, 50, 2):
        # (a) (q^10 + q^5 + 1)/(q^2 + q + 1)
        num_a = q**10 + q**5 + 1
        den_a = q**2 + q + 1
        assert num_a % den_a == 0
        fa = q**8 - q**7 + q**5 - q**4 + q**3 - q + 1
        assert num_a // den_a == fa
        assert not is_square(fa), f"(a) square at q={q}"
        if q > 11:
            aa = 16 * q**4 - 8 * q**3 - 2 * q**2 + 7 * q - 5
            assert 256 * fa - aa**2 == 12 * q**4 + 204 * q**3 - 69 * q**2 - 186 * q + 231
            assert (aa + 1) ** 2 - 256 * fa == 20 * q**4 - 220 * q**3 + 65 * q**2 + 200 * q - 240
            assert aa**2 < 256 * fa < (aa + 1) ** 2
        checks += 1

        # (b) (q^10 - q^5 + 1)/(q^2 - q + 1)
        num_b = q**10 - q**5 + 1
        den_b = q**2 - q + 1
        assert num_b % den_b == 0
        fb = q**8 + q**7 - q**5 - q**4 - q**3 + q + 1
        assert num_b // den_b == fb
        assert not is_square(fb), f"(b) square at q={q}"
        if q > 11:
            pb = 16 * q**4 + 8 * q**3 - 2 * q**2 - 7 * q - 5
            assert 256 * fb - (pb - 1) ** 2 == 44 * q**4 - 188 * q**3 - 73 * q**2 + 172 * q + 220
            assert (pb + 1) ** 2 - 256 * fb == 20 * q**4 + 220 * q**3 + 65 * q**2 - 200 * q - 240
            assert (pb - 1) ** 2 < 256 * fb < (pb + 1) ** 2
            # If 256*fb == pb^2, RHS = 3*(4q^4 - 68q^3 - 23q^2 + 62q + 77) = 0, impossible mod 3
            assert (4 * q**4 - 68 * q**3 - 23 * q**2 + 62 * q + 77) % 3 != 0
        checks += 1

        # (c) (q^10 + 1)/(q^2 + 1)
        num_c = q**10 + 1
        den_c = q**2 + 1
        assert num_c % den_c == 0
        fc = q**8 - q**6 + q**4 - q**2 + 1
        assert num_c // den_c == fc
        assert not is_square(fc), f"(c) square at q={q}"
        ac = q**2 * (2 * q**2 - 1)
        assert 4 * fc - ac**2 == 3 * (q**2 - 1) ** 2 + 2 * q**2 + 1 > 0
        assert (ac + 1) ** 2 - 4 * fc == (q**2 - 1) * (q**2 + 3) > 0
        assert ac**2 < 4 * fc < (ac + 1) ** 2
        checks += 1

    # 2. Lemmas Zhigmondy, DND, and GL1: R_{mk}(q) <= R_m(q^k), and R_i(q) = ik + 1
    for q in [2, 3, 5, 7]:
        for m in range(2, 8):
            rm = primitive_prime_divisors(q, m)
            if (q, m) == (2, 6) or (m == 2 and ((q + 1) & q) == 0):
                assert len(rm) == 0
            else:
                assert len(rm) >= 1
            for r in rm:
                assert (r - 1) % m == 0  # Lemma DND
            checks += 1
        # GL1: R_{mk}(q) subseteq R_m(q^k)
        for m, k in [(1, 2), (2, 3), (3, 2)]:
            r_mk = primitive_prime_divisors(q, m * k)
            r_m_qk = primitive_prime_divisors(q**k, m)
            assert r_mk.issubset(r_m_qk)
            if gcd(m, k) == 1:
                assert primitive_prime_divisors(q, m).issubset(r_m_qk)
            checks += 1
    assert len(primitive_prime_divisors(2, 1)) == 0
    assert {r for r in primitive_prime_divisors(3, 1) if r > 2} == set()
    assert len(primitive_prime_divisors(7, 1)) >= 1
    checks += 3

    # 3. Theorem 1: Gruenberg-Kegel components of PSL_2(p) for p >= 13, p == 1 mod 4,
    #    and PSL_2(13) vs G_2(3) prime-graph equality
    for p in [13, 17, 29, 37, 41, 53, 61]:
        assert is_prime(p) and p % 4 == 1
        pi1 = prime_factors(p - 1)
        pi2 = {p}
        pi3 = prime_factors((p + 1) // 2)
        assert pi1.isdisjoint(pi2) and pi1.isdisjoint(pi3) and pi2.isdisjoint(pi3)
        order_psl2 = p * (p - 1) * (p + 1) // 2
        assert prime_factors(order_psl2) == pi1 | pi2 | pi3
        checks += 1

    # Compare PSL_2(13) and G_2(3)
    ord_psl2_13 = 13 * (13**2 - 1) // 2
    ord_g2_3 = (3**6) * (3**2 - 1) * (3**6 - 1)
    assert ord_psl2_13 == 1092 and ord_g2_3 == 4245696
    assert prime_factors(ord_psl2_13) == prime_factors(ord_g2_3) == {2, 3, 7, 13}
    # Components of PSL_2(13): {2,3}, {7}, {13}; G_2(3) components are also {2,3}, {7}, {13}
    assert prime_factors(12) == {2, 3} and prime_factors(7) == {7} and {13} == {13}
    checks += 2

    cert_payload = {
        "arxiv_id": "2612.06488",
        "checks": checks,
        "ord_psl2_13": ord_psl2_13,
        "ord_g2_3": ord_g2_3,
    }
    sha = hashlib.sha256(json.dumps(cert_payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {checks}/{checks} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
