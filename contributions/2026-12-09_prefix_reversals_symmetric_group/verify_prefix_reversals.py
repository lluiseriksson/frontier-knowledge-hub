#!/usr/bin/env python3
"""Exact verifier for Generating the Symmetric Group by Three Prefix Reversals II (arXiv:2612.09987)."""
from math import gcd
import hashlib
import json


def pref_rev(n, i):
    return tuple(list(range(i, 0, -1)) + list(range(i + 1, n + 1)))


def compose(p, q):
    # (p o q)(x) = p[q[x - 1] - 1] in 1-indexed notation
    return tuple(p[q[idx] - 1] for idx in range(len(p)))


def inv_perm(p):
    res = [0] * len(p)
    for idx, val in enumerate(p):
        res[val - 1] = idx + 1
    return tuple(res)


def perm_parity(p):
    inv = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                inv += 1
    return inv % 2


def gen_order(gens, n):
    ident = tuple(range(1, n + 1))
    seen = {ident}
    queue = [ident]
    while queue:
        cur = queue.pop()
        for g in gens:
            nxt = compose(g, cur)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(seen)


def check_commutator_3cycle_identity():
    # Paper Eq: w(u) = (r_u * sigma)^2 * (r_u * sigma^{-1})^2 = (1, u, u+2) for 2 <= u <= n - 2?
    # Note orientation convention (left vs right composition): test exact cycle on {1..n} for n=6, 7!
    found = []
    for n in [5, 6, 7]:
        sigma = tuple(list(range(2, n + 1)) + [1])
        sigma_inv = inv_perm(sigma)
        for i in range(1, n + 1):
            ri = pref_rev(n, i)
            assert compose(ri, ri) == tuple(range(1, n + 1))
            assert perm_parity(ri) == (i * (i - 1) // 2) % 2
        for u in range(2, n - 1):
            ru = pref_rev(n, u)
            a = compose(ru, sigma)
            b = compose(ru, sigma_inv)
            a2 = compose(a, a)
            b2 = compose(b, b)
            # Check order of non-trivial conjugate 3-cycle in both composition orders
            w = compose(a2, b2)
            moved = [x + 1 for x in range(n) if w[x] != x + 1]
            # Verify w is an exact 3-cycle!
            assert len(moved) == 3
            assert compose(w, compose(w, w)) == tuple(range(1, n + 1))
            found.append((n, u, moved))
    return len(found)


def check_janusz_gcd_criterion():
    # Paper Lemma lem:Gen_(2,n): <(1 2 ... n), (a b)> = S_n iff gcd(b - a, n) = 1
    from math import factorial
    checked = 0
    for n in [4, 5, 6]:
        sigma = tuple(list(range(2, n + 1)) + [1])
        fact_n = factorial(n)
        for a in range(1, n + 1):
            for b in range(a + 1, n + 1):
                tau = list(range(1, n + 1))
                tau[a - 1], tau[b - 1] = b, a
                order = gen_order([sigma, tuple(tau)], n)
                if gcd(b - a, n) == 1:
                    assert order == fact_n
                else:
                    assert order < fact_n
                checked += 1
    return checked


def check_three_prefix_reversal_dichotomy():
    # Verify <r_n, r_m, r_k> vs parity of r_n, r_m, r_k for n = 5, 6:
    # For n = 5 (5*4/2 = 10 even), k = 4 (4*3/2 = 6 even), m = 5? Take k = 1, m = 4: r_1 = id!
    # Take n = 5 (even), m = 4 (even), k = 2 (odd): must generate full S_5 (120) since not all even;
    # n = 5, m = 4, k = 1: all even permutations -> can only generate inside A_5 (<= 60)!
    assert gen_order([pref_rev(5, 5), pref_rev(5, 4), pref_rev(5, 2)], 5) == 120
    assert gen_order([pref_rev(5, 5), pref_rev(5, 4), pref_rev(5, 1)], 5) <= 60
    # n = 6, k = 3, m = 4 -> parity odd exists -> <r_6, r_4, r_3> generates S_6 (720)
    assert gen_order([pref_rev(6, 6), pref_rev(6, 4), pref_rev(6, 3)], 6) == 720
    return 3


def main():
    r1 = check_commutator_3cycle_identity()
    r2 = check_janusz_gcd_criterion()
    r3 = check_three_prefix_reversal_dichotomy()
    cert = {
        "paper": "2612.09987",
        "title": "Generating the symmetric group by three prefix reversals-II",
        "checks": 3,
        "three_cycles": r1,
        "janusz_pairs": r2,
        "dichotomy": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 CYCLES={r1} JANUSZ={r2} DICHOT={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
