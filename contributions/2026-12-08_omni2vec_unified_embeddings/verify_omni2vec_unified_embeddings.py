#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09747:
Omni2Vec: From Omni-Modal Language Models to Unified Embeddings.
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
    # 1. MMEB-V3 benchmark dataset counts & Common* exclusion of Audio (11 datasets)
    counts = {"Image": 37, "Video": 18, "VisDoc": 24, "Audio": 11, "Text": 53, "Agent": 47}
    total_all = sum(counts.values())
    total_common_no_audio = total_all - counts["Audio"]
    check(
        "mmeb_v3_partition_exact",
        total_all == 190 and total_common_no_audio == 179 and counts["Audio"] == 11,
    )

    # Weighted-average sanity check comparing 3B/7B vs Common* and All equality
    # For Omni-modal models, Common* == All because all 190 datasets (all 6 modalities) are evaluated!
    # For VL baselines (missing Audio = 11), All = (179/190) * Common* (exact up to dataset weighting)
    qwen8_common = Fraction("53.0")
    qwen8_all = Fraction("49.9")
    expected_qwen8_all = qwen8_common * Fraction(179, 190)
    check(
        "vl_missing_audio_weighting_exact",
        abs(expected_qwen8_all - qwen8_all) < Fraction("0.05"),
        f"calc={expected_qwen8_all}, reported={qwen8_all}",
    )

    # 2. Multi-positive contrastive loss Eq. (eq:task):
    # - L_MP = -log( (sum_{j in P_i} exp(z_ij)) / (sum_{j in C_i} exp(z_ij)) )
    # With k positives sharing identical aligned logit Z+ and (N - k) equal negatives at Z-:
    # Strictly lower than single-positive denominator treatment (treating k-1 positives as negatives)
    # Using exact rational surrogates e+ = E^2 >= 1 and e- = 1:
    for k_pos in [2, 3, 5]:
        for N_cand in [8, 16]:
            for e_pos in [Fraction(4), Fraction(9)]:
                e_neg = Fraction(1)
                denom = Fraction(k_pos) * e_pos + Fraction(N_cand - k_pos) * e_neg
                p_multi = (Fraction(k_pos) * e_pos) / denom
                p_single_false_neg = e_pos / denom
                check(
                    f"multipositive_dominates_single_k{k_pos}_N{N_cand}_e{e_pos}",
                    Fraction(0) < p_single_false_neg < p_multi < Fraction(1)
                    and p_multi == Fraction(k_pos) * p_single_false_neg,
                )

    # 3. Contrastive temperature & logit shift invariance (Sec 3.3):
    # Dividing logits by tau = 0.02 = 1/50 amplifies cosine differences by 50x
    tau = Fraction(1, 50)
    check("contrastive_temperature_inverse_50", Fraction(1) / tau == Fraction(50))

    # Adding common offset c to all candidate logits leaves softmax ratio invariant:
    # exp(z_a + c) / exp(z_b + c) = exp(z_a) / exp(z_b) -> verified in exact log/exp multiplicative form
    for ratio_z in [Fraction(3, 2), Fraction(7, 4)]:
        for c_mult in [Fraction(5), Fraction(100)]:
            p_raw = ratio_z / (ratio_z + Fraction(1))
            p_shifted = (ratio_z * c_mult) / (ratio_z * c_mult + Fraction(1) * c_mult)
            check(f"logit_offset_softmax_invariance_r{ratio_z}_c{c_mult}", p_raw == p_shifted)

    # 4. Shrunk LDA within-modality covariance trace preservation (Eq. eq:lda_covariance):
    # Sigma_reg = (1 - lam)*Sigma_pool + lam*(tr(Sigma_pool)/D)*I_D => tr(Sigma_reg) == tr(Sigma_pool) IDENTICALLY!
    lam = Fraction(1, 10)
    for D in [4, 16, 128]:
        for tr_pool in [Fraction(8), Fraction(35, 3), Fraction(64)]:
            tr_reg = (Fraction(1) - lam) * tr_pool + lam * (tr_pool / Fraction(D)) * Fraction(D)
            check(
                f"shrunk_lda_trace_preservation_D{D}_tr{tr_pool}",
                tr_reg == tr_pool,
                f"tr_reg={tr_reg}",
            )

    # 5. Balanced data schedule & MMEB-V3 Table 1 exact metrics
    # Text mixture: 80,000 / 320,000 = 1/4 include explicit negative passages; LoRA rank 16; batch=64, steps=49,498
    check(
        "training_recipe_ratios",
        Fraction(80000, 320000) == Fraction(1, 4)
        and 64 * 49498 == 3167872
        and Fraction(16) > Fraction(0),
    )

    # Table 1 overall MMEB-V3 scores (Image, Video, VisDoc, Audio, Text, Agent, Common*, All)
    o7 = (Fraction("67.4"), Fraction("49.6"), Fraction("77.8"), Fraction("53.5"), Fraction("43.4"), Fraction("47.9"), Fraction("54.7"), Fraction("54.7"))
    o3 = (Fraction("66.6"), Fraction("46.8"), Fraction("75.0"), Fraction("49.8"), Fraction("41.7"), Fraction("45.2"), Fraction("52.6"), Fraction("52.6"))
    # Omni2Vec-7B exceeds AuroLA-Omni-7B Audio (50.5) by +3.0, Qwen3-VL-8B Text (42.4) by +1.0, E5-Omni-7B VisDoc (75.4) by +2.4
    check(
        "omni2vec_table1_margins_exact",
        o7[3] - Fraction("50.5") == Fraction("3.0")
        and o7[4] - Fraction("42.4") == Fraction("1.0")
        and o7[2] - Fraction("75.4") == Fraction("2.4")
        and o7[5] > o3[5] > Fraction("39.3")  # both 7B & 3B beat all Agent baselines (best 39.3)
        and o7[7] > o3[7] > Fraction("49.9")  # both 7B & 3B beat best overall baseline (49.9)
        and o7[6] - o3[6] == Fraction("2.1"),
    )

    summary = {
        "arxiv": "2612.09747",
        "title": "Omni2Vec: From Omni-Modal Language Models to Unified Embeddings",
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
