#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09728:
PLASMAFLOW: Data-driven simulation of tokamak plasma diagnostics.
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
    # 1. Conditional Flow Matching linear interpolant x^tau = (1 - tau)*x^0 + tau*x^1
    # Exact constant vector field derivative: (x^{tau_2} - x^{tau_1}) / (tau_2 - tau_1) = x^1 - x^0
    for x0 in [Fraction(1, 4), Fraction(1, 2)]:
        for x1 in [Fraction(1, 10), Fraction(9, 10)]:
            v_star = x1 - x0
            for t1, t2 in [(Fraction(0), Fraction(1, 4)), (Fraction(1, 4), Fraction(3, 4)), (Fraction(3, 4), Fraction(1))]:
                xt1 = (Fraction(1) - t1) * x0 + t1 * x1
                xt2 = (Fraction(1) - t2) * x0 + t2 * x1
                slope = (xt2 - xt1) / (t2 - t1)
                check(
                    f"cfm_constant_velocity_x0{x0}_x1{x1}_{t1}_{t2}",
                    slope == v_star
                    and xt1 == x0 + t1 * v_star
                    and xt2 == x0 + t2 * v_star,
                    f"slope={slope}, v*={v_star}",
                )

    # 2. Time-warped Euler schedule tau_i = 1 - (1 - i/N)^2 for N = 120 steps (exact rationals)
    N = 120
    taus = [Fraction(1) - (Fraction(1) - Fraction(i, N)) ** 2 for i in range(N + 1)]
    check("euler_endpoints", taus[0] == Fraction(0) and taus[N] == Fraction(1))
    deltas = [taus[i + 1] - taus[i] for i in range(N)]
    check(
        "euler_telescope_sum_exact",
        sum(deltas) == Fraction(1),
        f"sum={sum(deltas)}",
    )
    # Exact closed form: delta_i = (2*(N - i) - 1) / N^2 strictly decreasing toward tau = 1
    for i in range(N):
        expected_delta = Fraction(2 * (N - i) - 1, N * N)
        check(f"euler_delta_exact_{i}", deltas[i] == expected_delta)
        if i + 1 < N:
            check(f"euler_step_shrinks_{i}", deltas[i + 1] < deltas[i])
            check(
                f"euler_constant_second_diff_{i}",
                deltas[i] - deltas[i + 1] == Fraction(2, N * N),
            )

    # Verify single Euler integration with exact velocity v* recovers x^1 cleanly in N=120 warped steps
    x0, x1 = Fraction(1, 2), Fraction(7, 8)
    v_star = x1 - x0
    x_sim = x0
    for dt in deltas:
        x_sim = x_sim + dt * v_star
    check("euler_exact_target_recovery", x_sim == x1, f"x_sim={x_sim}, x1={x1}")

    # 3. Architecture tensor dimensions & autoregressive rollout horizons (10 kHz sampling)
    Cx, Cc, L = 5, 3, 256
    ch_total = Cx + 1 + Cc
    span = 2 * L
    dt_ms = Fraction(L, 10)  # 256 samples @ 10 samples/ms = 25.6 ms
    check(
        "tensor_shape_and_window_ms",
        ch_total == 9 and span == 512 and dt_ms == Fraction(128, 5),
        f"ch={ch_total}, span={span}, dt_ms={dt_ms}",
    )
    check(
        "rollout_horizons_ms",
        Fraction(12) * dt_ms == Fraction(1536, 5)  # 307.2 ms -> 307 ms reported
        and Fraction(94) * dt_ms == Fraction(12032, 5),  # 2406.4 ms -> ~2.4 s reported
    )

    # 4. Table 1 benchmark verification:
    # (model: (early_pd_ot, early_pd_dN, early_dml_ot, early_dml_dN, early_dice,
    #          late_pd_ot,  late_pd_dN,  late_dml_ot,  late_dml_dN,  late_dice))
    table1 = {
        "PlasmaFlow": (
            Fraction("66.69"), Fraction("63.59"), Fraction("2.30"), Fraction("21.04"), Fraction("0.799"),
            Fraction("108.94"), Fraction("83.25"), Fraction("2.44"), Fraction("27.44"), Fraction("0.735"),
        ),
        "U-Net": (
            Fraction("149.33"), Fraction("165.00"), Fraction("8.25"), Fraction("196.44"), Fraction("0.750"),
            Fraction("205.47"), Fraction("166.88"), Fraction("9.63"), Fraction("204.21"), Fraction("0.643"),
        ),
        "TiDE": (
            Fraction("121.18"), Fraction("125.02"), Fraction("10.72"), Fraction("166.28"), Fraction("0.537"),
            Fraction("190.19"), Fraction("118.56"), Fraction("10.67"), Fraction("164.42"), Fraction("0.380"),
        ),
        "iTransformer": (
            Fraction("141.01"), Fraction("96.79"), Fraction("13.08"), Fraction("245.49"), Fraction("0.671"),
            Fraction("207.68"), Fraction("103.53"), Fraction("15.48"), Fraction("257.98"), Fraction("0.507"),
        ),
        "DLinear": (
            Fraction("162.96"), Fraction("302.65"), Fraction("4.68"), Fraction("106.28"), Fraction("0.778"),
            Fraction("221.59"), Fraction("301.00"), Fraction("4.85"), Fraction("120.56"), Fraction("0.533"),
        ),
    }
    pf = table1["PlasmaFlow"]
    baselines = [k for k in table1 if k != "PlasmaFlow"]
    for b in baselines:
        row = table1[b]
        # PlasmaFlow strictly best in both early and late halves on all 5 metrics
        for col in range(4):
            check(f"early_peak_best_vs_{b}_col{col}", pf[col] < row[col])
            check(f"late_peak_best_vs_{b}_col{col}", pf[5 + col] < row[5 + col])
        check(f"early_dice_best_vs_{b}", pf[4] > row[4])
        check(f"late_dice_best_vs_{b}", pf[9] > row[9])
        # Paper headline claim: PlasmaFlow's LATE half still beats EVERY baseline's EARLY half on all 4 peak metrics
        for col in range(4):
            check(f"late_pf_beats_early_{b}_col{col}", pf[5 + col] < row[col])

    # Verify Dice beats Constant L (0.476 early, 0.362 late)
    check("dice_beats_constant_L", pf[4] > Fraction("0.476") and pf[9] > Fraction("0.362"))

    # Peak-count error improvement over same-backbone U-Net (~2-2.6x PD, ~7-9x DML)
    unet = table1["U-Net"]
    ratio_pd_early = unet[1] / pf[1]
    ratio_pd_late = unet[6] / pf[6]
    ratio_dml_early = unet[3] / pf[3]
    ratio_dml_late = unet[8] / pf[8]
    check(
        "unet_peak_count_reduction_factors",
        Fraction("2.5") < ratio_pd_early < Fraction("2.7")
        and Fraction("2.0") < ratio_pd_late < Fraction("2.1")
        and Fraction("9.0") < ratio_dml_early < Fraction("9.5")
        and Fraction("7.4") < ratio_dml_late < Fraction("7.5"),
        f"pd={ratio_pd_early}/{ratio_pd_late}, dml={ratio_dml_early}/{ratio_dml_late}",
    )

    summary = {
        "arxiv": "2612.09728",
        "title": "PLASMAFLOW: Data-driven simulation of tokamak plasma diagnostics",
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
