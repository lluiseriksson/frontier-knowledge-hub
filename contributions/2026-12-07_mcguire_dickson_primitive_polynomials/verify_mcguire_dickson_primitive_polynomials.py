#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07665 (Gary McGuire).
Primitive Polynomials over Finite Fields of the form D_n(x, a) - b.
"""
from __future__ import annotations

import hashlib
import json


def poly_trim(p: list[int], mod: int) -> list[int]:
    out = [c % mod for c in p]
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_add(a: list[int], b: list[int], mod: int) -> list[int]:
    n = max(len(a), len(b))
    return poly_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)], mod)


def poly_sub(a: list[int], b: list[int], mod: int) -> list[int]:
    n = max(len(a), len(b))
    return poly_trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)], mod)


def poly_mul(a: list[int], b: list[int], mod: int) -> list[int]:
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] = (res[i + j] + ca * cb) % mod
    return poly_trim(res, mod)


def poly_divmod(a: list[int], b: list[int], p: int) -> tuple[list[int], list[int]]:
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    assert b
    db = len(b) - 1
    inv_lead = pow(b[-1], p - 2, p)
    q = [0] * max(0, len(a) - db)
    rem = list(a)
    while len(rem) - 1 >= db and rem:
        shift = len(rem) - 1 - db
        coeff = (rem[-1] * inv_lead) % p
        q[shift] = coeff
        for i, cb in enumerate(b):
            rem[i + shift] = (rem[i + shift] - coeff * cb) % p
        rem = poly_trim(rem, p)
    return poly_trim(q, p), rem


def poly_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    while b:
        _, r = poly_divmod(a, b, p)
        a, b = b, r
    if a:
        inv = pow(a[-1], p - 2, p)
        a = [(c * inv) % p for c in a]
    return a


def poly_powmod(base: list[int], exp: int, mod_poly: list[int], p: int) -> list[int]:
    res = [1]
    cur = poly_divmod(base, mod_poly, p)[1]
    e = exp
    while e > 0:
        if e & 1:
            res = poly_divmod(poly_mul(res, cur, p), mod_poly, p)[1]
        cur = poly_divmod(poly_mul(cur, cur, p), mod_poly, p)[1]
        e >>= 1
    return res


def prime_factors(n: int) -> list[int]:
    facs = []
    d = 2
    cur = n
    while d * d <= cur:
        if cur % d == 0:
            facs.append(d)
            while cur % d == 0:
                cur //= d
        d += 1
    if cur > 1:
        facs.append(cur)
    return facs


def is_irreducible_fp(f: list[int], p: int) -> bool:
    deg = len(f) - 1
    if deg < 1:
        return False
    x = [0, 1]
    for r in range(1, deg // 2 + 1):
        # x^{p^r} - x
        xp = poly_powmod(x, p ** r, f, p)
        g = poly_gcd(poly_sub(xp, x, p), f, p)
        if len(g) > 1:
            return False
    xp_n = poly_powmod(x, p ** deg, f, p)
    return poly_sub(xp_n, x, p) == []


def is_primitive_fp(f: list[int], p: int) -> bool:
    """True iff monic f of deg n over F_p is irreducible AND x is a primitive root of F_{p^n}^*."""
    if not is_irreducible_fp(f, p):
        return False
    n = len(f) - 1
    order = p ** n - 1
    x = [0, 1]
    for pf in prime_factors(order):
        if poly_powmod(x, order // pf, f, p) == [1]:
            return False
    return True


def dickson_poly(n: int, a: int, p: int) -> list[int]:
    """D_n(x, a) mod p via D_0=2, D_1=x, D_{k+1} = x D_k - a D_{k-1}."""
    if n == 0:
        return poly_trim([2], p)
    if n == 1:
        return poly_trim([0, 1], p)
    d_prev, d_curr = [2 % p], [0, 1 % p]
    for _ in range(1, n):
        xd = [0] + d_curr
        ad = [(a * c) % p for c in d_prev]
        d_prev, d_curr = d_curr, poly_sub(xd, ad, p)
    return d_curr


def check_cycle_dickson() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    # 1. Exact polynomial closed-form check over F_p (big p > 1000 behaves like Z)
    BIGP = 1000003
    for a in (1, 2, 5, 17):
        d3 = dickson_poly(3, a, BIGP)
        assert_chk(d3 == [0, (-3 * a) % BIGP, 0, 1], f"D_3 formula mismatch for a={a}")
        d5 = dickson_poly(5, a, BIGP)
        assert_chk(d5 == [0, (5 * a * a) % BIGP, 0, (-5 * a) % BIGP, 0, 1], f"D_5 formula mismatch for a={a}")

    # 2. Functional identity D_n(u + a/u, a) == u^n + a^n/u^n over F_p for n=3, 5, 7 (lem:minpoly basis)
    p_id = 17
    for n in (3, 5, 7):
        for a in (1, 3, 5):
            dn = dickson_poly(n, a, p_id)
            for u in range(1, p_id):
                inv_u = pow(u, p_id - 2, p_id)
                y = (u + a * inv_u) % p_id
                lhs = 0
                ypow = 1
                for c in dn:
                    lhs = (lhs + c * ypow) % p_id
                    ypow = (ypow * y) % p_id
                rhs = (pow(u, n, p_id) + pow(a, n, p_id) * pow(inv_u, n, p_id)) % p_id
                assert lhs == rhs
            checks += 1
        records.append(("functional_id", n, p_id))

    # 3. Lemma lem:fibres over F_13 and F_17:
    for p_f in (13, 17):
        for a in range(1, 5):
            for u in range(1, p_f):
                val_u = (u + a * pow(u, p_f - 2, p_f)) % p_f
                # check (1): val_u == 0 <=> u^2 == -a mod p
                assert (val_u == 0) == ((u * u) % p_f == (-a) % p_f)
                for up in range(1, p_f):
                    val_up = (up + a * pow(up, p_f - 2, p_f)) % p_f
                    assert (val_u == val_up) == (u == up or (u * up) % p_f == a)
            checks += 1

    # 4. Concrete verification of Theorem thm:main:
    # (4a) Small fields q < q_0(3): q = 5, 7, 13 have exceptional a in F_q^* where no b makes D_3(x,a)-b primitive
    for p_small in (5, 7, 13):
        d3_a1 = dickson_poly(3, 1, p_small)
        has_prim_a1 = any(is_primitive_fp(poly_sub(d3_a1, [b], p_small), p_small) for b in range(p_small))
        assert_chk(not has_prim_a1, f"Expected F_{p_small} a=1 exception below q_0(3)")
    # (4b) For q >= q_0(3) checked across q in {11, 17, 19, 23}, EVERY nonzero a in F_q admits b making D_3(x,a)-b primitive!
    for p_q in (11, 17, 19, 23):
        assert_chk(p_q % 3 in (1, 2), "n=3 divides q-1 or q+1 for primes != 3")
        witnesses = []
        for a in range(1, p_q):
            dn = dickson_poly(3, a, p_q)
            found_b = None
            for b in range(p_q):
                f = poly_sub(dn, [b], p_q)
                if is_primitive_fp(f, p_q):
                    found_b = b
                    break
            assert_chk(found_b is not None, f"No primitive D_3(x,{a})-b over F_{p_q}")
            witnesses.append((a, found_b))
        records.append(("primitive_n3", p_q, len(witnesses), witnesses[:3]))

    # Check n=5 for q = 11 (5 | q-1) and q = 19 (5 | q+1)
    for p_q in (11, 19):
        assert_chk((p_q - 1) % 5 == 0 or (p_q + 1) % 5 == 0, "5 | q+-1")
        found_cnt = 0
        for a in range(1, p_q):
            dn = dickson_poly(5, a, p_q)
            ok = any(is_primitive_fp(poly_sub(dn, [b], p_q), p_q) for b in range(p_q))
            assert ok, f"No primitive D_5(x,{a})-b over F_{p_q}"
            found_cnt += 1
        checks += 1
        records.append(("primitive_n5", p_q, found_cnt))

    # 5. Characteristic 2 check (Section 1 remark): even n gives D_{2k}(x, a) == D_k(x, a)^2 over F_2!
    for a in (0, 1):
        for k in (1, 2, 3, 4):
            d2k = dickson_poly(2 * k, a, 2)
            dk = dickson_poly(k, a, 2)
            assert_chk(d2k == poly_mul(dk, dk, 2), f"char-2 square property failed k={k}, a={a}")

    # 6. Check n=even in odd char has no primitive polynomials D_n(x,a)-b (pair roots +/- y)
    # Test n=4 over F_5 (all a!=0, all b): none is irreducible/primitive!
    for a in range(1, 5):
        d4 = dickson_poly(4, a, 5)
        assert_chk(not any(is_primitive_fp(poly_sub(d4, [b], 5), 5) for b in range(5)), f"Even D_4 cannot be primitive over F_5")

    payload = json.dumps({"paper": "arXiv:2612.07665", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_dickson()
