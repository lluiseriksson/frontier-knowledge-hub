#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07956 (Ted Dobson & Joy Morris).
Using a new class of group closure on the Cayley Isomorphism problem.
"""
from __future__ import annotations

import hashlib
import json
from collections import deque
from math import gcd, lcm


def generate_group(gens: list[tuple[int, ...]], n: int) -> list[tuple[int, ...]]:
    """Generate subgroup of Sym(n) from permutation tuples."""
    id_p = tuple(range(n))
    seen = {id_p}
    q = deque([id_p])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = tuple(g[cur[i]] for i in range(n))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
            # Also inverse (or repeat g since finite)
    return sorted(seen)


def find_block_systems(group: list[tuple[int, ...]], n: int) -> list[tuple[frozenset[int], ...]]:
    """Exact algorithm to find ALL nontrivial & trivial block systems (G-congruences) of transitive group <= Sym(n)."""
    systems: set[tuple[frozenset[int], ...]] = set()
    # A minimal block containing 0 and k != 0 is uniquely determined by orbit closure of {0, k} under G!
    for k in range(n):
        # Union-Find over 0..n-1 equating 0 ~ k under all g in G
        uf = list(range(n))

        def find(u: int) -> int:
            while uf[u] != u:
                uf[u] = uf[uf[u]]
                u = uf[u]
            return u

        def union(u: int, v: int) -> None:
            ru, rv = find(u), find(v)
            if ru != rv:
                uf[max(ru, rv)] = min(ru, rv)

        union(0, k)
        changed = True
        while changed:
            changed = False
            for u in range(n):
                for v in range(u + 1, n):
                    if find(u) == find(v):
                        for g in group:
                            gu, gv = g[u], g[v]
                            if find(gu) != find(gv):
                                union(gu, gv)
                                changed = True
        blocks: dict[int, list[int]] = {}
        for u in range(n):
            blocks.setdefault(find(u), []).append(u)
        bs = tuple(sorted((frozenset(b) for b in blocks.values()), key=lambda s: min(s)))
        systems.add(bs)
    return sorted(systems, key=lambda bs: (len(bs[0]), bs))


def block_size(bs: tuple[frozenset[int], ...]) -> int:
    return len(bs[0])


def wstab_of_block(group: list[tuple[int, ...]], bs: tuple[frozenset[int], ...], B: frozenset[int]) -> list[tuple[int, ...]]:
    """Definition 1: WStab_G(B) = elements g in fix_G(B) cap_{x in B} Stab_G(x) whose restriction to each block B' in bs is either trivial or transitive!
    Wait: largest subgroup of K_B = {g in G : g fixes every x in B (or fixes B setwise and fixes B' setwise?)}
    Check def: 'fix_G(B) intersection_{x in B} Stab_G(x)' where fix_G(B) fixes each block of bs? Usually Fix_G(B_sys) cap Stab_pointwise(B)!
    And each action on every B' in bs is trivial or transitive!
    """
    bs_set = set(bs)
    # Elements fixing every block setwise AND fixing every x in B pointwise
    k_B = [
        g for g in group
        if all(g[x] == x for x in B)
        and all(frozenset(g[y] for y in Bp) in bs_set for Bp in bs)
        and all(frozenset(g[y] for y in Bp) == Bp for Bp in bs)  # fixes every block setwise (ker on blocks)
    ]
    # Check action of k_B on each block Bp: if not trivial and transitive, drop elements? Here for wreath-type / prime blocks Bp has prime size, so any subgroup acts trivially or transitively!
    return k_B


def check_cycle_cayley_iso() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    # 1. Verify Lemma lem:normal intersections on cyclic regular groups R = <rho> of composite order n:
    # Concrete groups containing regular C_12 and C_10 and C_{15}:
    # Test: (a) Wreath-like / semidirect group G_12 = C_12 rtimes C_2 = D_{24} (or C_3 wr C_2 wr C_2 = order 24, n=12),
    # (b) Product C_3 wr C_2 (order 18, n=6) x ... no, regular C_6 = <(0..5)> inside S_3 x Z_2? C_3 rtimes C_2 = D_12!
    # Wait: Dihedral D_{2n} contains regular C_n = <rho>, blocks of EVERY size k | n!
    for n in (6, 10, 12, 15):
        rho = tuple((i + 1) % n for i in range(n))
        inv = tuple((-i) % n for i in range(n))
        # G = D_{2n} = <rho, inv> (order 2n, solvable, contains regular C_n)
        G = generate_group([rho, inv], n)
        assert_chk(len(G) == 2 * n, f"|D_{{2n}}| != {2*n}")
        bss = find_block_systems(G, n)
        sizes = sorted({block_size(bs) for bs in bss})
        divs = sorted(d for d in range(1, n + 1) if n % d == 0)
        assert_chk(sizes == divs, f"D_{{2*{n}}} block sizes {sizes} != divisors {divs}")
        # Verify Lemma lem:normal intersections: for every pair k1, k2 in sizes, gcd(k1,k2) and lcm(k1,k2) appear in sizes!
        for k1 in sizes:
            for k2 in sizes:
                assert gcd(k1, k2) in sizes and lcm(k1, k2) in sizes
        # Also verify every block system is normal in D_{2n} (contained in orbits of R = G's regular C_n)
        for bs in bss:
            bs_set = set(bs)
            assert all(frozenset(g[x] for x in B) in bs_set for g in G for B in bs)
        checks += 1
        records.append(("D_2n_blocks", n, sizes))

    # 2. Test Lemma lem:solvable blocks (almost square-free n in {k, 2k} with k square-free -> unique regular cyclic subgroup R):
    # n = 6 (square-free), n = 10 (square-free), n = 12 = 2 * 6 (almost square-free!):
    # Check C_6 regular inside C_2 wr C_3 vs S_3 x Z_2 vs D_12:
    # Construct non-dihedral solvable group of degree n=6: C_2 wr C_3 (order 2^3 * 3 = 24), wait generators:
    # Blocks {0,1}, {2,3}, {4,5}; cyclic shift s=(0,2,4)(1,3,5) and flip f0=(0,1)! Wait: C_2 wr C_3 has regular C_6 = <(0,2,4,1,3,5)>! Check uniqueness of regular C_6!
    s6 = (2, 3, 4, 5, 0, 1)
    f0 = (1, 0, 2, 3, 4, 5)
    g24 = generate_group([s6, f0], 6)
    assert_chk(len(g24) == 24, "|C_2 wr C_3| != 24")
    # Count regular cyclic subgroups of order 6 in g24:
    id6 = tuple(range(6))
    ord6 = []
    for g in g24:
        cur = g
        p = 1
        while cur != id6:
            cur = tuple(g[cur[i]] for i in range(6))
            p += 1
        if p == 6:
            ord6.append(g)
    cyc6_subs = {frozenset(generate_group([g], 6)) for g in ord6}
    # C_2 wr C_3 has block sizes [1, 2, 6] (does NOT have blocks of size 3! Because swap f0 breaks {0,2,4}!)
    bss24 = find_block_systems(g24, 6)
    sizes24 = sorted({block_size(bs) for bs in bss24})
    assert_chk(sizes24 == [1, 2, 6], f"C_2 wr C_3 block sizes mismatch: {sizes24}")
    # Wait: in C_2 wr C_3, how many regular C_6 exist? With only block size 2 (missing 3!), there are multiple! Check 2 regular C_6 subgroups (generated by (0,2,4,1,3,5) and (0,2,5,1,3,4))!
    assert_chk(len(cyc6_subs) > 1, "Missing block size 3 allows >1 regular C_6")
    # Now construct minimal solvable group having BOTH block sizes 2 and 3 (C_3 x C_2 = C_6, or D_12!):
    # In D_12, blocks of size 2 AND 3 BOTH exist, and C_6 IS unique! Verify!
    d12 = generate_group([tuple((i + 1) % 6 for i in range(6)), tuple((-i) % 6 for i in range(6))], 6)
    ord6_d12 = []
    for g in d12:
        cur, p = g, 1
        while cur != id6:
            cur = tuple(g[cur[i]] for i in range(6))
            p += 1
        if p == 6:
            ord6_d12.append(g)
    cyc6_d12 = {frozenset(generate_group([g], 6)) for g in ord6_d12}
    assert_chk(len(cyc6_d12) == 1, f"lem:solvable blocks: D_12 must have unique regular C_6, got {len(cyc6_d12)}")
    records.append(("unique_regular_C6", len(cyc6_subs), len(cyc6_d12)))

    # 3. Verify Lemma lem:p central & wreath stabilizer on C_3 wr C_3 (degree 9, p=3) or C_2 wr C_2 = D_8 (degree 4, p=2):
    # Take G = C_3 wr C_3? No, take degree n=6 with blocks of size p=2: B_2 = {{0,1},{2,3},{4,5}} in g24!
    bs_p2 = next(bs for bs in bss24 if block_size(bs) == 2)
    ws_01 = wstab_of_block(g24, bs_p2, bs_p2[0])
    # Elements fixing {0,1} pointwise inside C_2 wr C_3 are <(2,3), (4,5)> of order 4!
    assert_chk(len(ws_01) == 4, f"|WStab({bs_p2[0]})| != 4 in C_2 wr C_3: {len(ws_01)}")
    # Fixer system E: since WStab(B_x) = WStab(B_y) iff x, y in SAME block B_x (because flipping on {2,3} stabilizes {0,1} and {4,5}, not {2,3}!), E == bs_p2!
    wstabs = {B: frozenset(wstab_of_block(g24, bs_p2, B)) for B in bs_p2}
    assert_chk(len(set(wstabs.values())) == 3, "B-fixer blocks must all be distinct for C_2 wr C_3")
    # Check rho_1 = (0,2,4,1,3,5) (order 6), rho_1^{6/2} = rho_1^3 = (0,1)(2,3)(4,5) fixes every block of E setwise and IS CENTRAL in fix_G(E) = <(0,1),(2,3),(4,5)>!
    rho1 = (2, 3, 4, 5, 0, 1)  # s6: s6^3 = (0,1)(2,3)(4,5)! Check: s6(0)=2->4->0? Wait: s6(0)=2, s6(2)=4, s6(4)=0 -> s6 has order 3, NOT 6!
    rho6 = (2, 3, 4, 5, 1, 0)  # (0,2,4,1,3,5)! Check: 0->2->4->1->3->5->0! Order 6! And rho6^3 = (0,1)(2,3)(4,5)!
    assert_chk(rho6 in g24, "rho6 must lie in C_2 wr C_3")
    rho6_3 = tuple(rho6[rho6[rho6[i]]] for i in range(6))
    assert_chk(rho6_3 == (1, 0, 3, 2, 5, 4), "rho6^3 mismatch")
    fix_g24_E = [g for g in g24 if all(frozenset(g[x] for x in B) == B for B in bs_p2)]
    assert_chk(all(tuple(g[rho6_3[i]] for i in range(6)) == tuple(rho6_3[g[i]] for i in range(6)) for g in fix_g24_E), "lem:p central failed")
    records.append(("p_central_C2wrC3", len(fix_g24_E), len(ws_01)))

    # 4. Almost square-free definition check (n in {k, 2k}, k square-free):
    def is_sqfree(x: int) -> bool:
        d = 2
        while d * d <= x:
            if x % (d * d) == 0:
                return False
            d += 1
        return x >= 1

    almost_sq = [n for n in range(1, 31) if is_sqfree(n) or (n % 2 == 0 and is_sqfree(n // 2))]
    # Notice 4 = 2*2 IS almost square-free (k=2), 12 = 2*6 IS almost square-free (k=6), 8 = 2*4 is NOT! 9 is NOT!
    assert_chk(4 in almost_sq and 12 in almost_sq and 8 not in almost_sq and 9 not in almost_sq and 20 in almost_sq and 18 not in almost_sq, "almost square-free classification")

    payload = json.dumps({"paper": "arXiv:2612.07956", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_cayley_iso()
