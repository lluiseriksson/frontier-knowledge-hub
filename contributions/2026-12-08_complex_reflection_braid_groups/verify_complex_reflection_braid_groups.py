#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11026 (complex reflection & braid groups)."""
import hashlib
import itertools
import json
import math


def mul_monomial(g1, g2, d_mod: int | None):
    """
    Monomial matrix A = [x^{k_1},...,x^{k_n} | sigma] has A_{i, sigma(i)} = x^{k_i}.
    Then (AB)_{i, tau(sigma(i))} = A_{i, sigma(i)} * B_{sigma(i), tau(sigma(i))}
                                 = x^{k_i + m_{sigma(i)}}!
    """
    k, s = g1
    m, t = g2
    n = len(k)
    nk = [k[i] + m[s[i]] for i in range(n)]
    if d_mod is not None:
        nk = [v % d_mod for v in nk]
    nt = tuple(t[s[i]] for i in range(n))
    return (nk, nt)


def pow_monomial(g, e: int, d_mod: int | None):
    n = len(g[0])
    cur = ([0] * n, tuple(range(n)))
    for _ in range(e):
        cur = mul_monomial(cur, g, d_mod)
    return cur


def cycle_decomp(perm: tuple[int, ...]) -> list[list[int]]:
    n = len(perm)
    seen = [False] * n
    cycles = []
    for i in range(n):
        if not seen[i]:
            c = []
            cur = i
            while not seen[cur]:
                seen[cur] = True
                c.append(cur)
                cur = perm[cur]
            cycles.append(c)
    return cycles


def reflection_type_i(n: int, i: int, j: int, k: int, d_mod: int | None):
    assert 0 <= i < j < n
    exps = [0] * n
    exps[i] = (-k) % d_mod if d_mod else -k
    exps[j] = k % d_mod if d_mod else k
    perm = list(range(n))
    perm[i], perm[j] = perm[j], perm[i]
    return (exps, tuple(perm))


def reflection_type_ii(n: int, i: int, k: int, d_mod: int | None):
    assert 0 <= i < n
    exps = [0] * n
    exps[i] = k % d_mod if d_mod else k
    return (exps, tuple(range(n)))


def main() -> None:
    checks = 0

    # 1. Verify Lemma 2.1: G(inf, 1, n) = G(inf, inf, n) rtimes Z via exact split
    for n in (3, 4):
        id_perm = tuple(range(n))
        g_samples = [
            ([2, -1, 3, 0][:n], (1, 2, 0, 3)[:n]),
            ([-4, 2, 1, 5][:n], (2, 0, 1, 3)[:n]),
        ]
        for k, s in g_samples:
            r = sum(k)
            h_part = ([r] + [0] * (n - 1), id_perm)
            gprime_part = ([k[0] - r] + k[1:], s)
            assert sum(gprime_part[0]) == 0
            assert mul_monomial(h_part, gprime_part, None) == (k, s)
            checks += 1

    # 2. Verify Type I & Type II reflection properties, cycle weights & orders in G(d,1,n)
    for d in (2, 3, 4, 6):
        n = 3
        id_elt = ([0] * n, tuple(range(n)))
        # Group cardinalities |G(d,1,3)| = d^3 * 6, |G(d,d,3)| = d^2 * 6
        elems_gd1 = [
            (list(k), p)
            for k in itertools.product(range(d), repeat=n)
            for p in itertools.permutations(range(n))
        ]
        elems_gdd = [g for g in elems_gd1 if sum(g[0]) % d == 0]
        assert len(elems_gd1) == (d ** n) * math.factorial(n)
        assert len(elems_gdd) == (d ** (n - 1)) * math.factorial(n)
        checks += 2

        # Type I reflections: s(i,j;k)^2 = 1 and belong to G(d,d,n)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(1, d):
                    s1 = reflection_type_i(n, i, j, k, d)
                    assert sum(s1[0]) % d == 0
                    assert pow_monomial(s1, 2, d) == id_elt
                    # Count eigenvalue-1 multiplicity via Lemma 2.3(c): cycle sums == 0 (mod d)
                    mult1 = sum(1 for cyc in cycle_decomp(s1[1]) if sum(s1[0][idx] for idx in cyc) % d == 0)
                    assert mult1 == n - 1  # hyperplane fixed pointwise!
                    checks += 1

        # Type II reflections: order = d / gcd(d, k), fix hyperplane (mult1 == n - 1), not in G(d,d,n)
        for i in range(n):
            for k in range(1, d):
                s2 = reflection_type_ii(n, i, k, d)
                assert sum(s2[0]) % d != 0
                expected_ord = d // math.gcd(d, k)
                assert pow_monomial(s2, expected_ord, d) == id_elt
                for e in range(1, expected_ord):
                    assert pow_monomial(s2, e, d) != id_elt
                mult1 = sum(1 for cyc in cycle_decomp(s2[1]) if sum(s2[0][idx] for idx in cyc) % d == 0)
                assert mult1 == n - 1
                checks += 1

    # 3. Verify B_3 Artin braid relation vs monomial image
    # Note standard S_3 braid sigma_1 = (0<->1), sigma_2 = (1<->2) satisfy s1 s2 s1 = s2 s1 s2
    sig1 = reflection_type_i(3, 0, 1, 1, 4)
    sig2 = reflection_type_i(3, 1, 2, 0, 4)
    lhs = mul_monomial(mul_monomial(sig1, sig2, 4), sig1, 4)
    rhs = mul_monomial(mul_monomial(sig2, sig1, 4), sig2, 4)
    assert lhs == rhs
    checks += 1

    payload = {
        "arxiv_id": "2612.11026",
        "max_d": 6,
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
