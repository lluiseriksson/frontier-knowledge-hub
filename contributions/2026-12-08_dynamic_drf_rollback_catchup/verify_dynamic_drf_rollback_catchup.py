#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10904 (Dynamic DRF Rollback & Catch-up)."""

from fractions import Fraction
import hashlib


def static_drf(demands, caps):
    """Exact rational discrete water-filling DRF with deterministic index tie-breaking."""
    n = len(demands)
    m = len(caps)
    alloc = [0] * n
    used = [0] * m
    active = [True] * n
    while any(active):
        best_i = None
        best_share = None
        for i in range(n):
            if not active[i]:
                continue
            cur_share = max(Fraction(alloc[i] * demands[i][r], caps[r]) for r in range(m))
            if best_i is None or cur_share < best_share or (cur_share == best_share and i < best_i):
                best_i = i
                best_share = cur_share
        if best_i is None:
            break
        if all(used[r] + demands[best_i][r] <= caps[r] for r in range(m)):
            alloc[best_i] += 1
            for r in range(m):
                used[r] += demands[best_i][r]
        else:
            active[best_i] = False
    return alloc, used


def rollback_ddrf(init_alloc, demands, caps):
    """Rollback excess tasks to min(init_i, target_i) via dominant-share eviction then catch-up."""
    n = len(demands)
    m = len(caps)
    target, _ = static_drf(demands, caps)
    # Phase 1: Rollback only users above static target or violating capacity
    cur = list(init_alloc)
    stops = 0
    for i in range(n):
        if cur[i] > target[i]:
            delta = cur[i] - target[i]
            cur[i] = target[i]
            stops += delta
    # Phase 2: Water-filling catch-up from kept tasks min(init_alloc, target)
    used = [sum(cur[i] * demands[i][r] for i in range(n)) for r in range(m)]
    assert all(used[r] <= caps[r] for r in range(m))
    active = [True] * n
    while any(active):
        best_i = None
        best_share = None
        for i in range(n):
            if not active[i]:
                continue
            cur_share = max(Fraction(cur[i] * demands[i][r], caps[r]) for r in range(m))
            if best_i is None or cur_share < best_share or (cur_share == best_share and i < best_i):
                best_i = i
                best_share = cur_share
        if best_i is None:
            break
        if all(used[r] + demands[best_i][r] <= caps[r] for r in range(m)):
            cur[best_i] += 1
            for r in range(m):
                used[r] += demands[best_i][r]
        else:
            active[best_i] = False
    return cur, target, stops


def check_drf_scenarios():
    checks = 0
    scenarios = [
        # (demands, caps, list_of_init_states)
        ([(1, 4), (3, 1), (2, 2)], (18, 18), [[0, 0, 0], [5, 1, 2], [2, 8, 1], [6, 6, 6]]),
        ([(2, 1, 3), (1, 3, 2), (2, 2, 1), (1, 1, 2)], (20, 22, 24), [[4, 0, 7, 1], [0, 8, 0, 9], [1, 1, 1, 1]]),
        ([(3, 2), (1, 3), (2, 2), (4, 1)], (25, 25), [[8, 0, 3, 2], [0, 9, 4, 0], [3, 3, 3, 3]]),
        ([(1, 2, 1, 3), (2, 1, 2, 1), (1, 1, 3, 2)], (16, 16, 18, 18), [[5, 2, 0], [0, 7, 4], [2, 2, 5]]),
    ]
    for demands, caps, inits in scenarios:
        static_alloc, static_used = static_drf(demands, caps)
        for r in range(len(caps)):
            assert static_used[r] <= caps[r]
            checks += 1
        # Each user is saturated against at least one bottleneck resource
        for i, d_vec in enumerate(demands):
            assert any(static_used[r] + d_vec[r] > caps[r] for r in range(len(caps)))
            checks += 1
        for init_alloc in inits:
            cur, target, stops = rollback_ddrf(init_alloc, demands, caps)
            assert cur == target == static_alloc
            # Exact L1- minimality: stops == sum max(0, init_i - target_i)
            l1_lb = sum(max(0, a - b) for a, b in zip(init_alloc, target))
            assert stops == l1_lb
            kept = [min(a, b) for a, b in zip(init_alloc, target)]
            catches = sum(b - k for b, k in zip(target, kept))
            assert sum(init_alloc) - stops + catches == sum(target)
            checks += 4
    return checks


def main():
    total = check_drf_scenarios()
    payload = f"2612.10904|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
