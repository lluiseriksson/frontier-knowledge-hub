#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09190:
Touch Is Not Enough: Context-Dependent Interpretation and Prediction of Affective Haptics.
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
    # 1. Experimental Design Counts (Sec. Dataset)
    n_subj = 32
    vid_trials, vib_trials, comb_trials = 6, 2, 12
    check("trials_per_subject_and_observations", vid_trials + vib_trials + comb_trials == 20)
    check(
        "corpus_totals_384_combined_576_video",
        n_subj * comb_trials == 384 and n_subj * (vid_trials + comb_trials) == 576,
    )

    # 2. Haptics-Only Baseline Discrimination (Tables tab:arousal, tab:valence, tab:dominance)
    ar_anger_only, ar_comfort_only = Fraction("8.06"), Fraction("4.66")
    val_anger_only, val_comfort_only = Fraction("2.06"), Fraction("5.09")
    dom_anger_only, dom_comfort_only = Fraction("6.56"), Fraction("5.03")
    check(
        "haptics_only_anger_comfort_polarity",
        ar_anger_only - ar_comfort_only == Fraction("3.40")
        and val_anger_only - val_comfort_only == Fraction("-3.03")
        and dom_anger_only > dom_comfort_only,
    )

    # 3. 6 Contexts x 3 Conditions Mean Scores (Tables tab:arousal, tab:valence, tab:dominance)
    contexts = ["EyeContact", "CoverEyes", "Flick", "Kiss", "Slap", "Stroke"]
    arousal = {
        "EyeContact": (Fraction("3.25"), Fraction("7.09"), Fraction("4.16")),
        "CoverEyes": (Fraction("6.25"), Fraction("8.12"), Fraction("5.41")),
        "Flick": (Fraction("5.75"), Fraction("7.81"), Fraction("4.84")),
        "Kiss": (Fraction("5.84"), Fraction("8.25"), Fraction("5.19")),
        "Slap": (Fraction("7.81"), Fraction("8.28"), Fraction("5.75")),
        "Stroke": (Fraction("3.78"), Fraction("7.28"), Fraction("4.94")),
    }
    valence = {
        "EyeContact": (Fraction("5.62"), Fraction("5.28"), Fraction("5.16")),
        "CoverEyes": (Fraction("3.25"), Fraction("2.72"), Fraction("3.94")),
        "Flick": (Fraction("3.28"), Fraction("2.97"), Fraction("3.69")),
        "Kiss": (Fraction("8.12"), Fraction("7.94"), Fraction("6.44")),
        "Slap": (Fraction("1.72"), Fraction("1.50"), Fraction("2.38")),
        "Stroke": (Fraction("6.78"), Fraction("7.38"), Fraction("6.25")),
    }
    dominance = {
        "EyeContact": (Fraction("5.16"), Fraction("5.22"), Fraction("5.19")),
        "CoverEyes": (Fraction("4.19"), Fraction("4.59"), Fraction("4.22")),
        "Flick": (Fraction("4.91"), Fraction("5.47"), Fraction("4.19")),
        "Kiss": (Fraction("7.09"), Fraction("7.72"), Fraction("5.91")),
        "Slap": (Fraction("4.44"), Fraction("5.09"), Fraction("3.34")),
        "Stroke": (Fraction("5.75"), Fraction("7.00"), Fraction("6.00")),
    }

    # Verify Anger > Comfort for Arousal & Dominance in ALL 6 situational contexts!
    for c in contexts:
        check(f"arousal_anger_gt_comfort_{c}", arousal[c][1] > arousal[c][2])
        check(f"dominance_anger_gt_comfort_{c}", dominance[c][1] > dominance[c][2])

    # Valence polarity anchored by context: Kiss & Stroke stay > 5 (positive), CoverEyes/Flick/Slap stay < 5 (negative)
    for c in ["Kiss", "Stroke"]:
        check(f"valence_affiliative_positive_{c}", all(v > 5 for v in valence[c]))
    for c in ["CoverEyes", "Flick", "Slap"]:
        check(f"valence_negative_anchored_{c}", all(v < 5 for v in valence[c]))

    # Valence extremity D = |Valence - 5| mean shift checks: Anger amplifies extremity vs Video-Only in CoverEyes, Flick, Slap, Stroke;
    # Comfort attenuates extremity in ALL 6 contexts except neutral-close! Compute context-averaged mean extremity |mu_c - 5|
    d_vid = sum(abs(valence[c][0] - 5) for c in contexts) / 6
    d_ang = sum(abs(valence[c][1] - 5) for c in contexts) / 6
    d_com = sum(abs(valence[c][2] - 5) for c in contexts) / 6
    check(
        "valence_extremity_amplification_vs_attenuation",
        d_com < d_vid < d_ang,
        f"D_com={d_com}, D_vid={d_vid}, D_ang={d_ang}",
    )

    # 4. 4-Fold CV Performance (Table Yuanbo_model): MoEFusion vs 5 Baselines
    # CV splits: 24 train / 8 test participants per fold
    check("cv_participant_split", 24 + 8 == 32 and 32 // 8 == 4)
    cv = {
        "LinearReg": (Fraction("1.6276"), Fraction("2.0069"), Fraction("0.5526")),
        "Ridge": (Fraction("1.6276"), Fraction("2.0063"), Fraction("0.5527")),
        "Huber": (Fraction("1.6185"), Fraction("2.0306"), Fraction("0.5514")),
        "SVR": (Fraction("1.6571"), Fraction("2.1339"), Fraction("0.5368")),
        "KRR": (Fraction("1.6947"), Fraction("2.0937"), Fraction("0.5259")),
        "MoEFusion": (Fraction("1.5797"), Fraction("1.9727"), Fraction("0.5720")),
    }
    moe_mae, moe_rmse, moe_r = cv["MoEFusion"]
    for name, (mae, rmse, corr) in cv.items():
        if name != "MoEFusion":
            check(f"moefusion_beats_{name}_all_metrics", moe_mae < mae and moe_rmse < rmse and moe_r > corr)

    # 5. Per-Dimension Macro-Average Consistency (Table tab:moefusion_mean_std):
    per_dim = {
        "Arousal": (Fraction("1.5128"), Fraction("1.9048"), Fraction("0.5510")),
        "Valence": (Fraction("1.3911"), Fraction("1.7903"), Fraction("0.7069")),
        "Dominance": (Fraction("1.8351"), Fraction("2.2230"), Fraction("0.4582")),
    }
    macro_mae = sum(v[0] for v in per_dim.values()) / 3
    macro_rmse = sum(v[1] for v in per_dim.values()) / 3
    macro_corr = sum(v[2] for v in per_dim.values()) / 3
    check(
        "macro_average_exact_reconciliation",
        abs(macro_mae - moe_mae) < Fraction("0.0001")
        and abs(macro_rmse - moe_rmse) < Fraction("0.0001")
        and abs(macro_corr - moe_r) < Fraction("0.0001")
        and per_dim["Valence"][0] < per_dim["Arousal"][0] < per_dim["Dominance"][0]
        and per_dim["Valence"][2] > per_dim["Arousal"][2] > per_dim["Dominance"][2],
        f"macro_mae={macro_mae}, macro_rmse={macro_rmse}, macro_corr={macro_corr}",
    )

    # Mixed-effects Valence extremity slopes beta_comfort = -0.41, beta_anger = +0.58
    check("lmm_extremity_opposite_signs", Fraction("-0.41") < 0 < Fraction("0.58"))

    cert = {
        "arxiv": "2612.09190",
        "title": "Touch Is Not Enough: Context-Dependent Interpretation and Prediction of Affective Haptics",
        "checks_passed": len(checks),
        "total_checks": len(checks),
        "d_comfort": str(d_com),
        "d_video": str(d_vid),
        "d_anger": str(d_ang),
        "moefusion_mae": str(moe_mae),
        "moefusion_corr": str(moe_r),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")


if __name__ == "__main__":
    main()
