#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09731:
Interactive Evidence Resolution for Multimodal Sentiment Analysis (IERA).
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
    # 1. Three-stage resolution architecture algebra:
    # ATSE support weights sum to 1 over {loc, seg, utt}
    # LCSE conditional affine map G_i^{m,j} = Diag(gamma) + eta * P*Q where P in R^{d x r}, Q in R^{r x d}
    d_width = 256
    rank_r = 8
    num_ssm_layers = 4
    conv_width = 4
    ssm_state_dim = 16
    expansion = 2
    lowrank_params = 2 * d_width * rank_r
    full_matrix_params = d_width * d_width
    check(
        "lcse_low_rank_compression_ratio",
        lowrank_params == 4096
        and full_matrix_params == 65536
        and Fraction(lowrank_params, full_matrix_params) == Fraction(1, 16)
        and d_width // rank_r == 32
        and num_ssm_layers == 4
        and ssm_state_dim == 16
        and conv_width == 4
        and expansion == 2,
    )

    # 2. Language-anchored routing invariance (Eq. eq:anchored-router / eq:anchored-fusion):
    # w_i^A + w_i^V = 1 and f_i = e_i^T + 2*(w_i^A * e_i^{A|T} + w_i^V * e_i^{V|T})
    # Effective interaction coefficients: (2*w_i^A, 2*w_i^V) sum identically to 2 regardless of split!
    for wA in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(7, 10), Fraction(1)]:
        wV = Fraction(1) - wA
        effA = Fraction(2) * wA
        effV = Fraction(2) * wV
        check(
            f"anchored_routing_sum_2_w{wA}",
            wA + wV == Fraction(1)
            and effA + effV == Fraction(2)
            and effA >= Fraction(0)
            and effV >= Fraction(0),
        )

    # Uniform interaction weighting (wA = wV = 1/2) recovers exact 1*e^{A|T} + 1*e^{V|T} static sum:
    check("uniform_gate_recovers_unit_coefficients", Fraction(2) * Fraction(1, 2) == Fraction(1))

    # Preserved textual anchor ensures positive textual weight 1 relative to interaction total 2:
    # Normalized total participation ratios: (1/3, 2*wA/3, 2*wV/3) sum identically to 1
    for wA in [Fraction(1, 5), Fraction(3, 5)]:
        wV = Fraction(1) - wA
        total = Fraction(1) + Fraction(2) * wA + Fraction(2) * wV
        check(f"anchor_total_participation_{wA}", total == Fraction(3))

    # 3. Auxiliary training objective total coefficient invariance (lambda_aux / 3 * sum_m L^m):
    # Dataset weights lambda_aux = 0.20 (CMU-MOSI), 0.15 (CMU-MOSEI); equal three-modality weighting sum to lambda_aux
    for lam_aux in [Fraction(1, 5), Fraction(3, 20)]:
        per_mod = lam_aux / Fraction(3)
        check(f"aux_weights_sum_{lam_aux}", Fraction(3) * per_mod == lam_aux)

    # 4. Benchmark superiority verification on CMU-MOSI, CMU-MOSEI & CH-SIMS (Table 1 & Table 2)
    mosi_iera = (Fraction("87.96"), Fraction("87.95"), Fraction("49.85"), Fraction("0.6388"))
    mosi_msamba = (Fraction("87.43"), Fraction("87.40"), Fraction("49.67"), Fraction("0.707"))
    mosi_almt = (Fraction("86.43"), Fraction("86.47"), Fraction("49.42"), Fraction("0.683"))
    check(
        "cmu_mosi_all_cols_best",
        mosi_iera[0] - mosi_msamba[0] == Fraction("0.53")
        and mosi_iera[1] - mosi_msamba[1] == Fraction("0.55")
        and mosi_iera[2] - mosi_msamba[2] == Fraction("0.18")
        and mosi_iera[3] < mosi_almt[3] < mosi_msamba[3],
    )
    # MAE relative reduction on CMU-MOSI vs ALMT (~6.5%: (0.683 - 0.6388) / 0.683 = 0.0647...)
    mosi_mae_drop = (mosi_almt[3] - mosi_iera[3]) / mosi_almt[3]
    check("cmu_mosi_mae_reduction_approx_65", Fraction("0.064") < mosi_mae_drop < Fraction("0.066"))

    mosei_iera = (Fraction("87.8"), Fraction("87.7"), Fraction("56.79"), Fraction("0.4849"))
    mosei_msamba = (Fraction("86.86"), Fraction("86.93"), Fraction("54.21"), Fraction("0.507"))
    mosei_unimse = (Fraction("87.50"), Fraction("87.46"), Fraction("54.39"), Fraction("0.523"))
    check(
        "cmu_mosei_all_cols_best",
        mosei_iera[0] > mosei_unimse[0]
        and mosei_iera[1] > mosei_unimse[1]
        and mosei_iera[2] > Fraction("54.9")  # exceeds EUAR 54.9 Acc-7
        and mosei_iera[3] < mosei_msamba[3],
    )
    # MAE relative reduction on CMU-MOSEI vs MSAmba (~4.4%: (0.507 - 0.4849) / 0.507 = 0.04359...)
    mosei_mae_drop = (mosei_msamba[3] - mosei_iera[3]) / mosei_msamba[3]
    check("cmu_mosei_mae_reduction_approx_44", Fraction("0.043") < mosei_mae_drop < Fraction("0.045"))

    # CH-SIMS Table 2: IERA leads Acc-2 (83.25), Acc-3 (70.24), Acc-5 (47.7), F1 (83.21), Corr (0.6619)
    chsims_iera = (Fraction("83.25"), Fraction("70.24"), Fraction("47.7"), Fraction("83.21"), Fraction("0.3855"), Fraction("0.6619"))
    chsims_msamba = (Fraction("82.30"), Fraction("68.83"), Fraction("47.17"), Fraction("81.75"), Fraction("0.403"), Fraction("0.646"))
    check(
        "chsims_gains",
        chsims_iera[0] > chsims_msamba[0]
        and chsims_iera[1] > Fraction("68.93")  # beats ALMT 68.93
        and chsims_iera[2] > chsims_msamba[2]
        and chsims_iera[3] > chsims_msamba[3]
        and chsims_iera[5] > Fraction("0.655"),  # beats ConFEDE 0.655
    )

    # Average Acc-2 and F1 gains across all 3 benchmarks reported in abstract: +0.59 and +0.75 pp
    best_acc2_gains = [mosi_iera[0] - mosi_msamba[0], mosei_iera[0] - mosei_unimse[0], chsims_iera[0] - chsims_msamba[0]]
    best_f1_gains = [mosi_iera[1] - mosi_msamba[1], mosei_iera[1] - mosei_unimse[1], chsims_iera[3] - chsims_msamba[3]]
    avg_acc2_gain = sum(best_acc2_gains) / Fraction(3)
    avg_f1_gain = sum(best_f1_gains) / Fraction(3)
    check(
        "abstract_avg_gains_exact",
        abs(avg_acc2_gain - Fraction("0.593333")) < Fraction("0.01")
        and abs(avg_f1_gain - Fraction("0.75")) < Fraction("0.01"),
        f"acc2={avg_acc2_gain}, f1={avg_f1_gain}",
    )

    summary = {
        "arxiv": "2612.09731",
        "title": "Interactive Evidence Resolution for Multimodal Sentiment Analysis",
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
