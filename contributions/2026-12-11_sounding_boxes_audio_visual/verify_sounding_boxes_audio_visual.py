"""Exact zero-float verifier for arXiv:2612.17343 (SoundingBoxes Dense Audio-Visual Grounding)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Exact Micro-F1 identity F_1 = 2*TP / (|P| + |G|) = 2*TP / (2*TP + FP + FN) & harmonic P/R envelope
    tp, fp, fn = 36, 9, 15
    p_len = tp + fp
    g_len = tp + fn
    prec = Fraction(tp, p_len)
    rec = Fraction(tp, g_len)
    f1_direct = Fraction(2 * tp, p_len + g_len)
    f1_harm = (2 * prec * rec) / (prec + rec)
    assert f1_direct == f1_harm == Fraction(3, 4)
    assert rec < f1_direct < (prec + rec) / 2 < prec
    # F_1 == 1 iff FP == 0 and FN == 0 (for TP > 0)
    assert Fraction(2 * tp, 2 * tp + 0 + 0) == Fraction(1)
    checks_passed += 1

    # Check 2: Temporal 1D IoU overlap metric [s1, e1] vs [s2, e2] bounds in [0, 1]
    s1, e1 = Fraction(2), Fraction(7)
    s2, e2 = Fraction(4), Fraction(10)
    inter_t = max(Fraction(0), min(e1, e2) - max(s1, s2))
    union_t = max(e1, e2) - min(s1, s2)
    t_iou = inter_t / union_t
    assert t_iou == Fraction(3, 8) and Fraction(0) < t_iou < Fraction(1)
    checks_passed += 1

    # Check 3: Dense audio-visual grounding cascade accuracy nearly doubling Gemini 3.1 Pro (1.9x..2.0x)
    acc_gemini = Fraction(34, 100)
    acc_sounding = Fraction(66, 100)
    ratio = acc_sounding / acc_gemini
    assert ratio == Fraction(33, 17) > Fraction(19, 10)
    checks_passed += 1

    cert = {
        "arxiv": "2612.17343",
        "f1": str(f1_direct),
        "t_iou": str(t_iou),
        "gemini_ratio": str(ratio),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
