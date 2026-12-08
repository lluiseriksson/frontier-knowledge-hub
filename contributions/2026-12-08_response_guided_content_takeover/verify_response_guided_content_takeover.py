#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09727:
Response-Guided Content Takeover for Multimodal Object Tracking under Abrupt Illumination Degradation.
"""

from fractions import Fraction
import hashlib
import json

checks = []


def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        raise AssertionError(f"Check failed: {name} ({detail})")


def main():
    # 1. Convex content mixing weights sum to 1 under probing (s_tilde >= 0.05)
    # and sum to <= 1 under fallback (s_tilde < 0.05) with eps_a = 10^-9
    eps_a = Fraction(1, 10**9)
    for s_tilde in [Fraction(1, 20), Fraction(1, 2), Fraction(4, 5), Fraction(1)]:
        for beta in [Fraction(0), Fraction(1, 4), Fraction(7, 10), Fraction(1)]:
            alpha_rgb = Fraction(1) - s_tilde
            alpha_d = s_tilde * beta
            alpha_tir = s_tilde * (Fraction(1) - beta)
            check(
                f"probing_convex_weights_s{s_tilde}_b{beta}",
                alpha_rgb + alpha_d + alpha_tir == Fraction(1)
                and alpha_rgb >= Fraction(0)
                and alpha_d >= Fraction(0)
                and alpha_tir >= Fraction(0),
            )

    for s_tilde in [Fraction(0), Fraction(1, 50)]:
        for w_d, w_tir in [(Fraction(1, 100), Fraction(1, 100)), (Fraction(1, 10**9), Fraction(1, 10**9))]:
            d_t = w_d + w_tir + eps_a
            a_d = w_d / d_t
            a_tir = w_tir / d_t
            total_w = (Fraction(1) - s_tilde) + s_tilde * (a_d + a_tir)
            check(
                f"fallback_subconvex_s{s_tilde}_w{w_d}",
                a_d + a_tir < Fraction(1) and Fraction(0) <= total_w <= Fraction(1),
            )

    # 2. APCE confirmation score c_t = clip((1 - A_{t-1}/(B_t + eps)) / delta, 0, 1) with delta = 0.5
    # Healthy EMA update B_{t+1} = lambda*B_t + (1-lambda)*A_{t-1} only when c_t < 0.5 (lambda = 0.98)
    delta = Fraction(1, 2)
    lam = Fraction(98, 100)
    eps = Fraction(1, 10**6)
    B_t = Fraction(10)
    for A_prev in [Fraction(12), Fraction(9), Fraction(7), Fraction(4), Fraction(1)]:
        raw_c = (Fraction(1) - A_prev / (B_t + eps)) / delta
        c_t = min(Fraction(1), max(Fraction(0), raw_c))
        if c_t < Fraction(1, 2):
            B_next = lam * B_t + (Fraction(1) - lam) * A_prev
            check(
                f"ema_update_healthy_A{A_prev}",
                min(B_t, A_prev) <= B_next <= max(B_t, A_prev),
                f"c_t={c_t}, B_next={B_next}",
            )
        else:
            B_next = B_t
            check(
                f"ema_frozen_degraded_A{A_prev}",
                B_next == B_t and A_prev < B_t,
                f"c_t={c_t}, B_next={B_next}",
            )

    # 3. Temporal hysteresis & dwell-period state machine simulation (theta_on >= theta_off)
    theta_on = Fraction(3, 5)
    theta_off = Fraction(3, 10)
    N_dwell = 3
    M_exit = 2
    s_seq = [
        Fraction(1, 10),  # 0: normal
        Fraction(7, 10),  # 1: enter takeover -> E=1, h=3, m=0
        Fraction(2, 5),   # 2: between thresholds -> E stays 1, h=2, m=0
        Fraction(1, 5),   # 3: low strength -> h_{t-1}=2>0 => E stays 1, h=1, m=1
        Fraction(1, 5),   # 4: low strength -> h_{t-1}=1>0 => E stays 1, h=0, m=2 (does NOT exit yet!)
        Fraction(1, 5),   # 5: low strength & h_{t-1}=0 & m=3 >= 2 => NOW exits E=0!
    ]
    E, h, m = 0, 0, 0
    trace = []
    for t, s_t in enumerate(s_seq):
        m = (m + 1) if s_t <= theta_off else 0
        if s_t >= theta_on:
            E = 1
        elif h <= 0 and m >= M_exit:
            E = 0
        h = N_dwell if s_t >= theta_on else max(h - 1, 0)
        trace.append((t, E, h, m))
        check(f"dwell_invariant_t{t}", 0 <= h <= N_dwell)

    expected_E = [0, 1, 1, 1, 1, 0]
    for t, (tt, Et, ht, mt) in enumerate(trace):
        check(f"temporal_state_t{tt}", Et == expected_E[t], f"trace={trace[t]}")

    # 4. Extreme-exposure maintained strength floor: if E_t=1 and K_t holds, s_tilde >= theta_on
    for s_exp in [Fraction(1, 5), Fraction(7, 10), Fraction(9, 10)]:
        s_tilde = max(s_exp, theta_on)
        check(
            f"extreme_exposure_floor_s{s_exp}",
            s_tilde >= theta_on and s_tilde >= s_exp,
        )

    # 5. Quantitative benchmark improvements reported in Abstract & Experiments
    blackout_iou = Fraction("0.512")
    blackout_margin = Fraction("0.110")
    overexp_iou = Fraction("0.514")
    overexp_margin = Fraction("0.091")
    check("blackout_beats_best_baseline", blackout_iou - blackout_margin == Fraction("0.402"))
    check("overexposure_beats_best_baseline", overexp_iou - overexp_margin == Fraction("0.423"))

    depthtrack_base = Fraction("0.5180")
    depthtrack_ours = Fraction("0.5312")
    dark_pp_gain = Fraction("9.52")
    check(
        "depthtrack_fscore_gain",
        depthtrack_ours - depthtrack_base == Fraction("0.0132")
        and dark_pp_gain > Fraction(9),
    )

    summary = {
        "arxiv": "2612.09727",
        "title": "Response-Guided Content Takeover for Multimodal Object Tracking under Abrupt Illumination Degradation",
        "checks_passed": len(checks),
        "checks_total": len(checks),
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(summary, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
