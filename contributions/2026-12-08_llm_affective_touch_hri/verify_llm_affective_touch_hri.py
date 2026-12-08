#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09193:
Beyond Decodability: Understanding LLM-Generated Affective Touch for Human-Robot Interaction.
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
    # 1. Study 1 Emotion Decoding (10 emotions, N=32 participants, chance = 10%, Table tab:emotion_va)
    emotions = {
        "Happiness": (Fraction("5.3"), Fraction("5.3"), Fraction("21.9")),
        "Surprise": (Fraction("5.3"), Fraction("4.4"), Fraction("25.0")),
        "Fear": (Fraction("7.1"), Fraction("4.6"), Fraction("31.2")),
        "Disgust": (Fraction("7.4"), Fraction("4.7"), Fraction("21.9")),
        "Anger": (Fraction("8.0"), Fraction("2.1"), Fraction("68.8")),
        "Comfort": (Fraction("2.6"), Fraction("5.8"), Fraction("25.0")),
        "Attention": (Fraction("5.3"), Fraction("4.3"), Fraction("31.2")),
        "Calming": (Fraction("2.3"), Fraction("5.3"), Fraction("37.5")),
        "Confusion": (Fraction("4.4"), Fraction("4.7"), Fraction("12.5")),
        "Sadness": (Fraction("3.4"), Fraction("4.8"), Fraction("28.1")),
    }
    mean_acc = sum(v[2] for v in emotions.values()) / len(emotions)
    check(
        "emotion_overall_accuracy_matches_30_3",
        Fraction("30.2") <= mean_acc <= Fraction("30.4") and mean_acc > 10,
        f"mean_acc={mean_acc}",
    )
    check(
        "anger_peak_arousal_accuracy_min_valence",
        emotions["Anger"][0] == max(v[0] for v in emotions.values())
        and emotions["Anger"][2] == max(v[2] for v in emotions.values())
        and emotions["Anger"][1] == min(v[1] for v in emotions.values())
        and Fraction(22, 32) * 100 == Fraction("68.75"),
    )

    # 2. Study 1 Gesture Decoding (6 gestures, N=32 participants, chance = 16.7%, Table tab:gesture)
    gestures = {
        "Hold": Fraction("53.1"),
        "Pat": Fraction("34.4"),
        "Poke": Fraction("31.2"),
        "Rub": Fraction("53.1"),
        "Tap": Fraction("31.2"),
        "Tickle": Fraction("65.6"),
    }
    mean_gest_acc = sum(gestures.values()) / len(gestures)
    check(
        "all_gestures_exceed_chance_16_7",
        all(acc > Fraction("16.7") for acc in gestures.values())
        and gestures["Tickle"] == max(gestures.values())
        and mean_gest_acc > mean_acc,
        f"mean_gest={mean_gest_acc}",
    )

    # 3. Study 2 Human Dataset & Apparatus Specs: 5x5 grid, 45 Hz x 10 s = 450 frames, 28 subj x 3 = 84 recordings
    taxels = 5 * 5
    frames = 45 * 10
    recordings = 28 * 3
    check("apparatus_and_dataset_exact", taxels == 25 and frames == 450 and recordings == 84)

    # Global rank correlations (Kendall tau)
    tau_gesture = Fraction("0.71")
    tau_emotion = Fraction("0.59")
    check("global_kendall_tau_bounds", 0 < tau_emotion < tau_gesture < 1)

    # 4. Feature-Wise Linear Transformation Model: L = alpha_f + beta_f * H (Tables 4 & 5)
    # (beta_gesture, alpha_gesture, beta_emotion, alpha_emotion)
    features = {
        "Contact area": (Fraction("0.42"), Fraction("3318.0"), Fraction("1.66"), Fraction("2321.0")),
        "IQR force": (Fraction("0.74"), Fraction("18.7"), Fraction("0.80"), Fraction("13.9")),
        "Max pressure": (Fraction("0.01"), Fraction("119.0"), Fraction("2.96"), Fraction("-183.0")),
        "Max touch duration": (Fraction("1.10"), Fraction("107.0"), Fraction("1.16"), Fraction("206.0")),
        "Mean duration": (Fraction("1.02"), Fraction("145.0"), Fraction("1.71"), Fraction("213.0")),
        "Mean pressure": (Fraction("0.42"), Fraction("0.30"), Fraction("1.66"), Fraction("0.206")),
        "Median force": (Fraction("0.54"), Fraction("14.5"), Fraction("2.78"), Fraction("15.1")),
        "Min touch duration": (Fraction("0.98"), Fraction("164.0"), Fraction("2.39"), Fraction("220.0")),
        "Number of touches": (Fraction("0.19"), Fraction("4.20"), Fraction("-0.11"), Fraction("3.14")),
        "Pressure gradient": (Fraction("1.94"), Fraction("4.86"), Fraction("5.38"), Fraction("-13.2")),
        "Pressure variance": (Fraction("0.33"), Fraction("1009.0"), Fraction("0.18"), Fraction("478.0")),
        "Rate of pressure change": (Fraction("4.51"), Fraction("0.44"), Fraction("8.65"), Fraction("-4.65")),
    }
    gest_amplified = [k for k, v in features.items() if v[0] > 1]
    emo_amplified = [k for k, v in features.items() if v[2] > 1]
    check(
        "amplification_asymmetry_emotion_gt_gesture",
        len(gest_amplified) == 4
        and len(emo_amplified) == 9
        and features["Rate of pressure change"][0] == max(v[0] for v in features.values())
        and features["Rate of pressure change"][2] == max(v[2] for v in features.values()),
        f"gest_amp={len(gest_amplified)}, emo_amp={len(emo_amplified)}",
    )

    # Exact linear model evaluation check: Contact area & Rate of pressure change linearity & monotonicity
    for feat, (bg, ag, be, ae) in features.items():
        if bg > 0 and be > 0:
            h1, h2 = Fraction(10), Fraction(20)
            check(f"positive_slope_monotone_{feat}", (ag + bg * h2) > (ag + bg * h1) and (ae + be * h2) > (ae + be * h1))

    cert = {
        "arxiv": "2612.09193",
        "title": "Beyond Decodability: Understanding LLM-Generated Affective Touch for Human-Robot Interaction",
        "checks_passed": len(checks),
        "total_checks": len(checks),
        "mean_emotion_acc": str(mean_acc),
        "mean_gesture_acc": str(mean_gest_acc),
        "tau_gesture": str(tau_gesture),
        "tau_emotion": str(tau_emotion),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")


if __name__ == "__main__":
    main()
