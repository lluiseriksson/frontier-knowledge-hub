#!/usr/bin/env python3
"""Exact-integer verifier for arXiv:2612.10295 (GraphicalDescentMajInv)."""

import hashlib
import itertools
import json


def relation_gt(n: int) -> set:
    """Standard greater-than relation U = {(x, y) : x > y} on [1..n]."""
    return {(x, y) for x in range(1, n + 1) for y in range(1, n + 1) if x > y}


def relation_complement(n: int, rel: set) -> set:
    """Complement bar{U} = ([1..n] x [1..n]) minus U."""
    return {(x, y) for x in range(1, n + 1) for y in range(1, n + 1) if (x, y) not in rel}


def perm_stats(pi: tuple, rel: set) -> tuple:
    """Return (des_U, maj_U, inv_U) for permutation pi."""
    n = len(pi)
    des = [i + 1 for i in range(n - 1) if (pi[i], pi[i + 1]) in rel]
    inv = sum(1 for i in range(n) for j in range(i + 1, n) if (pi[i], pi[j]) in rel)
    return len(des), sum(des), inv


def check_inversion_complementarity_and_carlitz() -> dict:
    # Check 1: Universal inversion complementarity inv_U(pi) + inv_{bar U}(pi) == n*(n-1)//2
    # Verified across all 24 permutations in S_4 for upward-closed threshold relation U_g
    n = 4
    # Upward-closed relation: x U y iff x - y >= 2 (threshold gap 2 satisfies eq:upward-closed)
    u_rel = {(x, y) for x in range(1, n + 1) for y in range(1, n + 1) if x - y >= 2}
    for x, y in u_rel:
        for z in range(1, n + 1):
            if z > x:
                assert (z, y) in u_rel
    u_bar = relation_complement(n, u_rel)
    total_pairs = n * (n - 1) // 2
    mah_gt_maj = {}
    mah_gt_inv = {}
    u_gt = relation_gt(n)
    for pi in itertools.permutations(range(1, n + 1)):
        _, _, inv_u = perm_stats(pi, u_rel)
        _, _, inv_ub = perm_stats(pi, u_bar)
        assert inv_u + inv_ub == total_pairs
        _, maj_s, inv_s = perm_stats(pi, u_gt)
        mah_gt_maj[maj_s] = mah_gt_maj.get(maj_s, 0) + 1
        mah_gt_inv[inv_s] = mah_gt_inv.get(inv_s, 0) + 1
    assert mah_gt_maj == mah_gt_inv == {0: 1, 1: 3, 2: 5, 3: 6, 4: 5, 5: 3, 6: 1}
    return {"mahonian_s4": mah_gt_maj}


def check_carlitz_insertion_bijection() -> dict:
    # Check 2: Carlitz insertion map S_{n-1} x {0..n-1} -> S_n preserves bijection count n! = (n-1)! * n
    n = 4
    seen = set()
    for pi in itertools.permutations(range(1, n)):
        for c in range(n):
            inserted = pi[:c] + (n,) + pi[c:]
            seen.add(inserted)
    assert len(seen) == 24
    return {"inserted_count": len(seen)}


def check_graphical_eulerian_sum() -> dict:
    # Check 3: Eulerian sum over S_4 for standard descent & threshold relation sum == n!
    n = 4
    u_gt = relation_gt(n)
    des_hist = {}
    stat_sum_total = 0
    for pi in itertools.permutations(range(1, n + 1)):
        d, maj_s, inv_s = perm_stats(pi, u_gt)
        des_hist[d] = des_hist.get(d, 0) + 1
        stat_sum_total += maj_s + (n * (n - 1) // 2 - inv_s)
    # Eulerian numbers A(4, k): {0:1, 1:11, 2:11, 3:1}, sum = 24
    assert des_hist == {0: 1, 1: 11, 2: 11, 3: 1}
    # Expected E[maj] = 24*3 = 72, E[C(4,2)-inv] = 24*3 = 72 => total stat_U = 144
    assert stat_sum_total == 144
    return {"eulerian_s4": des_hist, "stat_total": stat_sum_total}


def main() -> None:
    c1 = check_inversion_complementarity_and_carlitz()
    c2 = check_carlitz_insertion_bijection()
    c3 = check_graphical_eulerian_sum()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
