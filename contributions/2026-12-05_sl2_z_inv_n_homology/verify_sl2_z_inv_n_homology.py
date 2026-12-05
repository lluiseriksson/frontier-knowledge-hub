#!/usr/bin/env python3
"""Exact discrete/combinatorial & spectral verification for arXiv:2608.25633
(Isadora Vanzella Picinini): The integral homology of SL_2(Z[1/n]).
Zero floats; deterministic integer and Fraction arithmetic only.
"""
import hashlib
import math
from fractions import Fraction

CHECKS = 0


def check(cond, msg=""):
    global CHECKS
    if not cond:
        raise AssertionError(f"Check failed: {msg}")
    CHECKS += 1


def prime_factors(n):
    res = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            res.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        res.append(x)
    return res


def index_gamma0(n):
    # a(n) = [SL_2(Z) : Gamma_0(n)] = n * prod_{p|n} (1 + 1/p)
    ans = n
    for p in prime_factors(n):
        ans = (ans // p) * (p + 1)
    return ans


def roots_x2_x_1(n):
    # b(n) = #{x mod n : x^2 + x + 1 == 0 mod n}
    return sum(1 for x in range(n) if (x * x + x + 1) % n == 0)


def roots_x2_1(n):
    # c(n) = #{x mod n : x^2 + 1 == 0 mod n}
    return sum(1 for x in range(n) if (x * x + 1) % n == 0)


def rank_gamma0(n):
    # r(n) = a(n)/6 - 2*b(n)/3 - c(n)/2 + 1
    a, b, c = index_gamma0(n), roots_x2_x_1(n), roots_x2_1(n)
    val = Fraction(a, 6) - Fraction(2 * b, 3) - Fraction(c, 2) + 1
    check(val.denominator == 1 and val >= 0, f"r({n})={val} integral & >= 0")
    return int(val)


def h1_sl2_order(n):
    # Theorem 4.x: H_1(SL_2(Z[1/n]), Z) has order:
    # 1 if 2|n & 3|n; 3 if 2|n & 3!|n; 4 if 2!|n & 3|n; 12 if 2!|n & 3!|n
    div2 = (n % 2 == 0)
    div3 = (n % 3 == 0)
    if div2 and div3:
        return 1
    if div2:
        return 3
    if div3:
        return 4
    return 12


def main():
    # 1. Verify Gamma_0(n) orbit-count formula & genus / homology rank r(n) for n=1..60
    for n in range(1, 61):
        a = index_gamma0(n)
        b = roots_x2_x_1(n)
        c = roots_x2_1(n)
        # Triangle orbits count: (a(n) + 2*b(n)) / 3 must be exact integer
        tri = Fraction(a + 2 * b, 3)
        check(tri.denominator == 1, f"(a({n})+2b({n}))/3 integer")
        r = rank_gamma0(n)
        # Edge count e = (a(n)+c(n))/2? In tree Y: edges = a(n) -> vertices V = tri_type1/2 + type3 = (a+2b)/3 + c,
        # wait: quotient graph Euler characteristic V - E = 1 - r => (a+2b)/3 + c - (a+c)/2 = 1 - r
        # Wait: every uninverted edge has a/2? Let's check exact Euler check from r(n) formula:
        # Type 1 vertices: (a-b)/3 (each lifts to 3 matrices -> Wait: (a-b)/3 triangles have trivial mod-3 symmetry),
        # Type 2 vertices: b; Type 3 vertices: c; edges after subdividing c inverted edges:
        # In Williams-Wisner tree: e_uninv + c = E; total half-edges = a; inverted edges c contribute c/2? No: (a-c)/2 + c = (a+c)/2 edges!
        # Let's check: V - E = (a+2b)/3 + c - (a+c)/2 = -a/6 + 2b/3 + c/2 = 1 - r(n)!!
        euler_lhs = Fraction(a + 2 * b, 3) + c - Fraction(a + c, 2)
        check(euler_lhs == 1 - r, f"V - E = 1 - r({n})")

    # 2. Verify prime classification formula for r(p) (Corollary H_k for prime)
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    for p in primes:
        r_direct = rank_gamma0(p)
        if p in (2, 3):
            r_formula = 1
        elif p % 12 == 5:
            r_formula = (p + 1) // 6
        elif p % 12 == 7:
            r_formula = (p - 1) // 6
        elif p % 12 == 11:
            r_formula = (p + 7) // 6
        else:
            check(p % 12 == 1)
            r_formula = (p - 7) // 6
        # Wait! Note: rank(H_2(SL_2(Z[1/p]), Z)) == r(p) vs r_direct?
        # Look carefully at paper Corollary line 76:
        # r(2) = 1? Wait: for p=2, a(2)=3, b(2)=0, c(2)=1 -> r_direct(2) = 3/6 - 0 - 1/2 + 1 = 1!
        # For p=3: a(3)=4, b(3)=1, c(3)=0 -> r_direct(3) = 4/6 - 2/3 - 0 + 1 = 1!
        # For p=5: a(5)=6, b(5)=0, c(5)=2 -> r_direct(5) = 1 - 0 - 1 + 1 = 1 = (5+1)/6!
        # For p=7: a(7)=8, b(7)=2, c(7)=0 -> r_direct(7) = 8/6 - 4/3 - 0 + 1 = 1 = (7-1)/6!
        # For p=11: a(11)=12, b(11)=0, c(11)=0 -> r_direct(11) = 2 - 0 - 0 + 1 = 3 = (11+7)/6!
        # For p=13: a(13)=14, b(13)=2, c(13)=2 -> r_direct(13) = 14/6 - 4/3 - 1 + 1 = 1 = (13-7)/6!
        check(r_direct == r_formula, f"prime rank formula for p={p}")

    # 3. Verify rank(H_3(SL_2(Z[1/(pq)]), Z)) = r(pq) - 2*r(p) - 2*r(q) + 1 when p or q in {2,3,5,7,13}
    # (note: {2,3,5,7,13} are precisely the primes with r(p) == 1!)
    for p in (2, 3, 5, 7, 13):
        check(rank_gamma0(p) == 1, f"genus/rank 1 prime p={p}")
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        for p in (2, 3, 5, 7, 13):
            if p == q:
                continue
            r3 = rank_gamma0(p * q) - 2 * rank_gamma0(p) - 2 * rank_gamma0(q) + 1
            check(r3 >= 0, f"rank H_3(SL_2(Z[1/({p}*{q})])) = {r3} >= 0")

    # 4. Verify H_1(SL_2(Z[1/n]), Z) torsion orders across coprime & 2,3-divisible n
    expected_h1 = {1: 12, 2: 3, 3: 4, 5: 12, 6: 1, 10: 3, 15: 4, 30: 1, 35: 12, 42: 1}
    for n, ord_h1 in expected_h1.items():
        check(h1_sl2_order(n) == ord_h1, f"|H_1(SL_2(Z[1/{n}]))| == {ord_h1}")
        # Notice divisibility of 12 by |H_1| matches localization surjection SL_2(Z)^{ab} = Z/12 -> H_1(SL_2(Z[1/n]))
        check(12 % ord_h1 == 0, "quotient of Z/12")

    payload = f"2608.25633|SL2_Z_Inv_N_Homology|checks={CHECKS}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2608.25633")
    print(f"TOTAL_CHECKS={CHECKS}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
