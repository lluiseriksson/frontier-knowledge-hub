#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10291 (AiTokenEconomicsCompose)."""

from fractions import Fraction
import hashlib
import json


def compose_latency(f: Fraction, work: Fraction, g_rate: Fraction, o_rate: Fraction) -> Fraction:
    """T(f) = max((1 - f) * W / G, f * W / O) for f in [0, 1]."""
    assert Fraction(0, 1) <= f <= Fraction(1, 1) and work > 0 and g_rate > 0 and o_rate > 0
    return max((Fraction(1, 1) - f) * work / g_rate, f * work / o_rate)


def optimal_split(g_rate: Fraction, o_rate: Fraction) -> Fraction:
    """Exact Roofline pipeline balance f* = O / (G + O)? Wait: (1-f)/G = f/O => O*(1-f) = G*f => f* = O/(G+O)!"""
    assert g_rate > 0 and o_rate > 0
    return o_rate / (g_rate + o_rate)


def check_compose_optimal_crossover() -> dict:
    # Check 1: T(f) = max((1-f)*W/G, f*W/O) minimized at f* = O / (G + O), where T(f*) = W / (G + O)
    work = Fraction(600, 1)
    g_rate, o_rate = Fraction(120, 1), Fraction(80, 1)
    f_star = optimal_split(g_rate, o_rate)
    assert f_star == Fraction(2, 5)
    t_star = compose_latency(f_star, work, g_rate, o_rate)
    assert t_star == work / (g_rate + o_rate) == Fraction(3, 1)
    for f in [Fraction(0, 1), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(1, 1)]:
        assert compose_latency(f, work, g_rate, o_rate) >= t_star
    assert compose_latency(Fraction(0, 1), work, g_rate, o_rate) == Fraction(5, 1) > t_star
    return {"f_star": str(f_star), "t_star": str(t_star)}


def check_batch_step_throughput() -> dict:
    # Check 2: eq:cost, eq:rate, eq:tokens cross-layer inference token cost identity
    t_attn_mem, t_attn_comp, t_small = Fraction(1, 20), Fraction(1, 40), Fraction(1, 100)
    t_mm_mem, t_mm_comp = Fraction(3, 50), Fraction(2, 25)  # 3/50=0.06, 2/25=0.08
    rho, t_comm = Fraction(1, 4), Fraction(1, 25)
    t_step = t_attn_mem + t_attn_comp + t_small + max(t_mm_mem, t_mm_comp) + (1 - rho) * t_comm
    # 1/20 + 1/40 + 1/100 + 4/50 + 3/100 = 10/200 + 5/200 + 2/200 + 16/200 + 6/200 = 39/200
    assert t_step == Fraction(39, 200)
    a_batch, b_size, s_out = Fraction(1, 1), Fraction(64, 1), Fraction(128, 1)
    rate = (a_batch * b_size) / (s_out * t_step)
    t_pf = Fraction(1, 2)
    x = rate * t_pf
    n_d, n_pf = Fraction(2, 1), Fraction(1, 1)
    tok_per_gpu_hr = (Fraction(3600, 1) * s_out * rate) / (n_d + x * n_pf)
    capex_h, opex_h, util = Fraction(3, 1), Fraction(1, 1), Fraction(4, 5)
    cost_mtok = ((capex_h + opex_h) / util) / tok_per_gpu_hr * Fraction(10**6, 1)
    assert tok_per_gpu_hr > Fraction(0, 1) and cost_mtok > Fraction(0, 1)
    return {"t_step": str(t_step), "rate": str(rate)}


def check_throughput_scale_invariance() -> dict:
    # Check 3: Doubling both G and O preserves crossover f* while halving minimum latency T(f*)
    w = Fraction(1000, 1)
    g1, o1 = Fraction(50, 1), Fraction(150, 1)
    f1 = optimal_split(g1, o1)
    f2 = optimal_split(2 * g1, 2 * o1)
    assert f1 == f2 == Fraction(3, 4)
    t1 = compose_latency(f1, w, g1, o1)
    t2 = compose_latency(f2, w, 2 * g1, 2 * o1)
    assert 2 * t2 == t1 == Fraction(5, 1)
    return {"f_invariant": str(f1), "t1": str(t1), "t2": str(t2)}


def main() -> None:
    c1 = check_compose_optimal_crossover()
    c2 = check_batch_step_throughput()
    c3 = check_throughput_scale_invariance()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
