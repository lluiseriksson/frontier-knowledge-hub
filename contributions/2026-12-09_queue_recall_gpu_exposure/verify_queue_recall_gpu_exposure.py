#!/usr/bin/env python3
"""Exact-integer verifier for arXiv:2612.10348 (QueueRecallGpuExposure)."""

import hashlib
import json


def simulate_exposure(x0: int, p: list, s: list) -> list:
    """Exact recurrence x_q[e+1] = max(0, x_q[e] + p_q[e] - s_q[e])."""
    assert len(p) == len(s) and x0 >= 0
    xs = [x0]
    for pe, se in zip(p, s):
        xs.append(max(0, xs[-1] + pe - se))
    return xs


def simulate_host_stage(h0: int, a: list, p: list) -> list:
    """Exact recurrence h_q[e+1] = h_q[e] + a_q[e] - p_q[e]."""
    assert len(a) == len(p) and h0 >= 0
    hs = [h0]
    for ae, pe in zip(a, p):
        hs.append(hs[-1] + ae - pe)
    return hs


def check_exposure_drain_certificate() -> dict:
    # Check 1: Fence certificate x_q[e_f] <= kappa_q & protected window service drains exposure to 0
    x0 = 5
    kappa = 6
    assert x0 <= kappa
    p = [1, 1, 1]     # D^prot[e]
    s = [3, 4, 3]     # R[e]
    assert sum(s) >= sum(p) + kappa
    xs = simulate_exposure(x0, p, s)
    assert xs == [5, 3, 0, 0] and xs[-1] == 0
    return {"xs": xs, "sum_s": sum(s), "required": sum(p) + kappa}


def check_host_stage_conservation_and_frontier() -> dict:
    # Check 2: Conservation h_q[e] + sum_{tau < e} p_q[tau] == h_q[0] + sum_{tau < e} a_q[tau] & frontier f_q[e]
    h0 = 4
    a = [3, 2, 5, 1]
    p = [2, 3, 4, 2]
    frontier = [3, 6, 10, 12]
    hs = simulate_host_stage(h0, a, p)
    cum_p = 0
    cum_a = 0
    for e in range(len(p)):
        assert hs[e] + cum_p == h0 + cum_a
        cum_p += p[e]
        cum_a += a[e]
        assert cum_p <= frontier[e]
    assert hs[-1] + cum_p == h0 + cum_a
    return {"hs": hs, "cum_p": cum_p}


def check_epoch_dispatch_capacity() -> dict:
    # Check 3: Per-job budget sum_e g_i[e] = B_i, 0 <= g_i[e] <= b_c[e], sum_{i in q} g_i[e] <= G_q[e]
    budgets = [5, 4]
    b_c = [3, 3, 3]
    g_q = [5, 4, 4]
    alloc = [
        [2, 2, 1],
        [2, 1, 1],
    ]
    for i, bi in enumerate(budgets):
        assert sum(alloc[i]) == bi
        for e in range(3):
            assert 0 <= alloc[i][e] <= b_c[e]
    for e in range(3):
        assert sum(alloc[i][e] for i in range(2)) <= g_q[e]
    return {"budgets": budgets}


def main() -> None:
    c1 = check_exposure_drain_certificate()
    c2 = check_host_stage_conservation_and_frontier()
    c3 = check_epoch_dispatch_capacity()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
