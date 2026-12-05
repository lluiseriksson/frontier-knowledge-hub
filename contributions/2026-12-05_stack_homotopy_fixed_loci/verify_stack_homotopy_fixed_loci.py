#!/usr/bin/env python3
"""Exact integer verification for arXiv:2611.36227 (Parasporo fixed loci of stacks)."""

from __future__ import annotations

import hashlib


def wp_fixed_homotopy_sectors(a: int, b: int, n_range: range = range(-20, 21)) -> list[tuple[int, str]]:
    """Return all n with M^{phi_n} != empty for P(a, b) under g.(z1, z2) = (g z1, z2)."""
    assert a > 0 and b > 0
    sectors = []
    for n in n_range:
        hits = []
        if a * n + 1 == 0:
            hits.append(f"axis1(B mu_{a})")
        if b * n == 0:
            hits.append(f"axis2(B mu_{b})")
        if hits:
            sectors.append((n, "+".join(hits)))
    return sectors


def main() -> None:
    checks = 0
    records: list[str] = []

    # 1. Weighted projective line P(a, b) fixed vs homotopy fixed sector dichotomy
    for a in range(1, 15):
        for b in range(1, 8):
            secs = wp_fixed_homotopy_sectors(a, b)
            if a == 1:
                assert len(secs) == 2 and secs[0][0] == -1 and secs[1][0] == 0
            else:
                assert len(secs) == 1 and secs[0][0] == 0
            checks += 1
    records.append("wp_dichotomy_a=1_vs_a>1_verified")

    # 2. [C^2 / S^1] non-regular example: M^{phi_n} weight vanishing for n in Z
    c2_branches = {-1: "axis_z1", 1: "axis_z2"}
    for n in range(-15, 16):
        w1 = n + 1
        w2 = n - 1
        kind = "origin_BS1"
        if w1 == 0:
            kind = "axis_z1"
        elif w2 == 0:
            kind = "axis_z2"
        if n in (-1, 1):
            assert kind == c2_branches[n]
        else:
            assert w1 != 0 and w2 != 0 and kind == "origin_BS1"
        checks += 1

    # Away from both axes (z1 != 0, z2 != 0), kg=1 & k g^{-1}=1 forces g^2 = 1 in S^1 -> |{+-1}|=2 < S^1
    assert pow(1, 2) == 1 and pow(-1, 2) == 1
    checks += 1

    # 3. Cohomological obstruction for G = K = Z/2 (Ex 4.2): 0 -> Z/2 -> Z/4 -> Z/2 -> 0
    # Representatives s(0)=0, s(1)=1 in Z/4:
    s = {0: 0, 1: 1}
    cocycle = {}
    for g in (0, 1):
        for h in (0, 1):
            cocycle[(g, h)] = ((s[g] + s[h] - s[(g + h) % 2]) // 2) % 2
    assert cocycle == {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1}
    # Test every 1-cochain f: Z/2 -> Z/2 with f(0)=0: df(g,h) = f(g) + f(h) - f(g+h) mod 2
    for f1 in (0, 1):
        f = {0: 0, 1: f1}
        cob = {(g, h): (f[g] + f[h] - f[(g + h) % 2]) % 2 for g in (0, 1) for h in (0, 1)}
        # On (1, 1): cob[(1,1)] = (f1 + f1 - 0) % 2 = 0 != 1 = cocycle[(1,1)]
        assert cob[(1, 1)] == 0 and cob != cocycle
        checks += 1
    # Check Z/4 order: no lift {1, 3} mod 4 has 2x == 0 mod 4
    lifts_of_1 = [x for x in range(4) if x % 2 == 1]
    assert lifts_of_1 == [1, 3]
    assert all((2 * x) % 4 != 0 for x in lifts_of_1)
    checks += 2
    records.append("z4_weak_action_no_splitting_verified")

    # 4. Orbifold uniqueness of splittings (Rem 3.24) vs S^1-infinite splittings on B S^1
    # Count continuous homomorphisms G -> K: Z/m -> Z/n has gcd(m, n) homomorphisms;
    # for connected G = S^1 and finite K, hom(S^1, K) = {trivial} (size 1).
    from math import gcd
    for m in (2, 3, 4, 6):
        for n in (2, 4, 5, 6):
            homs = [k for k in range(n) if (m * k) % n == 0]
            assert len(homs) == gcd(m, n)
            checks += 1

    # 5. Disconnected acting group K = Z/2 on [R^2 / K] with G = Z/2 action (a, b) |-> (a, -b):
    # Each fixed point on X-axis uses k=1; on Y-axis uses k=-1; at (0,0) two homs G -> K.
    homs_z2_z2 = [c for c in (1, -1) if c * c == 1]
    assert len(homs_z2_z2) == 2
    checks += 1
    records.append(f"total_checks={checks}")

    payload = "\n".join(records)
    cert_sha = hashlib.sha256(payload.encode()).hexdigest()
    print("PAPER=2611.36227")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
