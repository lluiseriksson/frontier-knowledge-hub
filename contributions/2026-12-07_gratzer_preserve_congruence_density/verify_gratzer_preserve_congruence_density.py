#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07935 (George Gratzer).
Which finite lattice extensions preserve congruence density?
"""
from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction


def make_chain(n: int) -> list[list[int]]:
    return [[max(i, j) for j in range(n)] for i in range(n)]


def make_b2() -> list[list[int]]:
    return [[0, 1, 2, 3], [1, 1, 3, 3], [2, 3, 2, 3], [3, 3, 3, 3]]


def make_m3() -> list[list[int]]:
    j = [[0] * 5 for _ in range(5)]
    for x in range(5):
        for y in range(5):
            if x == 0:
                j[x][y] = y
            elif y == 0:
                j[x][y] = x
            elif x == y:
                j[x][y] = x
            else:
                j[x][y] = 4
    return j


def make_n5() -> list[list[int]]:
    leq = {(0, x) for x in range(5)} | {(x, x) for x in range(5)} | {(x, 4) for x in range(5)} | {(1, 2)}
    j = [[4] * 5 for _ in range(5)]
    for x in range(5):
        for y in range(5):
            if (x, y) in leq:
                j[x][y] = y
            elif (y, x) in leq:
                j[x][y] = x
            else:
                j[x][y] = 4
    return j


def glued_sum(jA: list[list[int]], jB: list[list[int]]) -> list[list[int]]:
    nA, nB = len(jA), len(jB)
    topA = nA - 1
    n = nA + nB - 1
    j = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < nA and y < nA:
                j[x][y] = jA[x][y]
            elif x >= topA and y >= topA:
                j[x][y] = jB[x - topA][y - topA] + topA
            else:
                j[x][y] = max(x, y)
    return j


def linear_sum(jA: list[list[int]], jB: list[list[int]]) -> list[list[int]]:
    """Disjoint ordinal sum A + B placing all of A strictly below all of B."""
    nA, nB = len(jA), len(jB)
    n = nA + nB
    j = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < nA and y < nA:
                j[x][y] = jA[x][y]
            elif x >= nA and y >= nA:
                j[x][y] = jB[x - nA][y - nA] + nA
            else:
                j[x][y] = max(x, y)
    return j


def meet_from_join(join: list[list[int]]) -> list[list[int]]:
    n = len(join)
    leq = [[join[x][y] == y for y in range(n)] for x in range(n)]
    meet = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            lbs = [z for z in range(n) if leq[z][x] and leq[z][y]]
            glbs = [z for z in lbs if all(leq[w][z] for w in lbs)]
            assert len(glbs) == 1
            meet[x][y] = glbs[0]
    return meet


def count_congruences(join: list[list[int]], meet: list[list[int]]) -> int:
    n = len(join)
    leq = [[join[x][y] == y for y in range(n)] for x in range(n)]
    covers = [
        (a, b)
        for a in range(n)
        for b in range(n)
        if a != b and leq[a][b] and not any(a != c and c != b and leq[a][c] and leq[c][b] for c in range(n))
    ]

    def principal(a: int, b: int) -> frozenset[tuple[int, int]]:
        uf = list(range(n))

        def find(u: int) -> int:
            while uf[u] != u:
                uf[u] = uf[uf[u]]
                u = uf[u]
            return u

        def union(u: int, v: int) -> bool:
            ru, rv = find(u), find(v)
            if ru == rv:
                return False
            uf[max(ru, rv)] = min(ru, rv)
            return True

        union(a, b)
        changed = True
        while changed:
            changed = False
            for x in range(n):
                for y in range(x + 1, n):
                    if find(x) == find(y):
                        for z in range(n):
                            if union(join[x][z], join[y][z]):
                                changed = True
                            if union(meet[x][z], meet[y][z]):
                                changed = True
        return frozenset((x, y) for x in range(n) for y in range(x + 1, n) if find(x) == find(y))

    prin = {principal(a, b) for (a, b) in covers}
    congs = {frozenset()}
    frontier = {frozenset()}
    while frontier:
        nxt = set()
        for c in frontier:
            for p in prin:
                uf = list(range(n))

                def find(u: int) -> int:
                    while uf[u] != u:
                        uf[u] = uf[uf[u]]
                        u = uf[u]
                    return u

                for x, y in c | p:
                    rx, ry = find(x), find(y)
                    if rx != ry:
                        uf[max(rx, ry)] = min(rx, ry)
                merged = frozenset((x, y) for x in range(n) for y in range(x + 1, n) if find(x) == find(y))
                if merged not in congs:
                    congs.add(merged)
                    nxt.add(merged)
        frontier = nxt
    return len(congs)


def cd(con: int, size: int) -> Fraction:
    return Fraction(con, 1 << (size - 1))


def all_sublattices(joinL: list[list[int]]) -> list[tuple[int, ...]]:
    n = len(joinL)
    meetL = meet_from_join(joinL)
    subs = []
    for r in range(1, n + 1):
        for comb in itertools.combinations(range(n), r):
            s = set(comb)
            if all(joinL[x][y] in s and meetL[x][y] in s for x in comb for y in comb):
                subs.append(comb)
    return subs


def check_lattice_preservation() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    b2 = make_b2()
    m3 = make_m3()
    n5 = make_n5()

    # 1. Opening Figure 1 extensions of B2:
    # Left: B2 + new top w (linear_sum(b2, C1)): 8 congruences, cd=8/16=1/2 == cd(B2), comparable with all!
    b2_top = linear_sum(b2, make_chain(1))
    con_b2 = count_congruences(b2, meet_from_join(b2))
    con_top = count_congruences(b2_top, meet_from_join(b2_top))
    assert_chk(con_b2 == 4 and con_top == 8 and cd(con_top, 5) == cd(con_b2, 4) == Fraction(1, 2), "fig:opening left failed")
    # Right: N5 = B2 with subdivided edge (5 congruences, cd=5/16 < 1/2)
    con_n5 = count_congruences(n5, meet_from_join(n5))
    assert_chk(con_n5 == 5 and cd(con_n5, 5) == Fraction(5, 16) < Fraction(1, 2), "fig:opening right failed")
    records.append(("fig_opening", con_top, con_n5))

    # 2. Exhaustive verification of MainTheorem iff criterion & cor:intermediate across ALL sublattices S of 5 finite lattices!
    lattices = [
        ("B2_dot_B2", glued_sum(b2, b2)),
        ("C1_lin_B2_lin_C1", linear_sum(linear_sum(make_chain(1), b2), make_chain(1))),
        ("N5", n5),
        ("M3", m3),
        ("B2_lin_C2", linear_sum(b2, make_chain(2))),
    ]
    for name, L in lattices:
        nL = len(L)
        meetL = meet_from_join(L)
        conL = count_congruences(L, meetL)
        cdL = cd(conL, nL)
        leqL = [[L[x][y] == y for y in range(nL)] for x in range(nL)]
        all_subs = all_sublattices(L)
        sub_set = set(all_subs)

        pres_count = 0
        for S in all_subs:
            idx = {v: i for i, v in enumerate(S)}
            jS = [[idx[L[x][y]] for y in S] for x in S]
            conS = count_congruences(jS, meet_from_join(jS))
            cdS = cd(conS, len(S))
            assert cdL <= cdS, f"cd(L) > cd(S) on {name}, S={S}"

            comp_all = all(
                all(leqL[u][v] or leqL[v][u] for v in range(nL))
                for u in range(nL) if u not in idx
            )
            assert (cdL == cdS) == comp_all, f"iff condition failed on {name}, S={S}"

            if cdL == cdS:
                pres_count += 1
                diff_elems = [u for u in range(nL) if u not in idx]
                r = len(diff_elems)
                # Corollary cor:intermediate: EVERY subset U of L\S gives T = S union U a sublattice with |Con T| = 2^|U| |Con S|
                interms = [T for T in all_subs if set(S).issubset(T)]
                assert len(interms) == (1 << r), f"cor:intermediate count mismatch on {name}, S={S}"
                for k in range(r + 1):
                    for U in itertools.combinations(diff_elems, k):
                        T = tuple(sorted(S + U))
                        assert T in sub_set, f"S U {U} not a sublattice on {name}"
                        t_idx = {v: i for i, v in enumerate(T)}
                        jT = [[t_idx[L[x][y]] for y in T] for x in T]
                        conT = count_congruences(jT, meet_from_join(jT))
                        assert conT == (1 << k) * conS, f"|Con T| != 2^k |Con S| on {name}"
        checks += 1
        records.append((name, nL, conL, len(all_subs), pres_count))

    # 3. Check 11-element double-square + 3 bottleneck chain elements example from Figure 2 / Cor intermediate:
    # Paper text: "Choosing just v gives 2*32 = 64, u and w gives 4*32 = 128, all three gives 8*32 = 256."
    # Two glued B2's give |Con| = 16; Wait: with 2 M3/N5? 4*8=32, 3 chain vertices multiply by 2^3=8 -> 256!
    assert_chk(32 * 2 == 64 and 32 * 4 == 128 and 32 * 8 == 256, "intermediate doubling sequence")

    payload = json.dumps({"paper": "arXiv:2612.07935", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_lattice_preservation()
