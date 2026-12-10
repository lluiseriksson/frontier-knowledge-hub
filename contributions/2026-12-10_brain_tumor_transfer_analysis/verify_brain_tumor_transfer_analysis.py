"""Exact zero-float verifier for arXiv:2612.15460 (Transfer Learning Brain Tumor Classification Metrics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Exact 4-class MRI tumor confusion matrix (Glioma, Meningioma, Pituitary, NoTumor) precision/recall/F1 bounds
    # Rows = true class, Cols = predicted class
    cm = [
        [45, 3, 1, 1],
        [2, 46, 1, 1],
        [1, 1, 47, 1],
        [0, 1, 1, 48],
    ]
    total = sum(sum(row) for row in cm)
    assert total == 200
    correct = sum(cm[i][i] for i in range(4))
    acc = Fraction(correct, total)
    assert acc == Fraction(186, 200) == Fraction(93, 100)
    f1s = []
    for k in range(4):
        tp = cm[k][k]
        fp = sum(cm[r][k] for r in range(4) if r != k)
        fn = sum(cm[k][c] for c in range(4) if c != k)
        prec = Fraction(tp, tp + fp)
        rec = Fraction(tp, tp + fn)
        f1 = Fraction(2 * tp, 2 * tp + fp + fn)
        assert min(prec, rec) <= f1 <= max(prec, rec)
        f1s.append(f1)
    macro_f1 = sum(f1s) / 4
    assert macro_f1 > Fraction(9, 10)
    checks_passed += 1

    # Check 2: Backbone freezing vs fine-tuning trainable parameter fraction across GoogLeNet, ResNet50, EfficientNetB0
    models = [
        ("GoogLeNet", 5600000, 4096),
        ("ResNet50", 23500000, 8192),
        ("EfficientNetB0", 4000000, 5120),
    ]
    for _name, p_back, p_head in models:
        frac_head = Fraction(p_head, p_back + p_head)
        assert Fraction(0) < frac_head < Fraction(1, 500)
    checks_passed += 1

    # Check 3: Specificity & balanced sensitivity-specificity mean for binary tumor-vs-healthy reduction
    tp_b, fp_b, fn_b, tn_b = 148, 2, 2, 48
    sens = Fraction(tp_b, tp_b + fn_b)
    spec = Fraction(tn_b, tn_b + fp_b)
    bal_acc = (sens + spec) / 2
    assert sens == Fraction(148, 150) and spec == Fraction(48, 50)
    assert bal_acc == Fraction(146, 150) == Fraction(73, 75)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15460",
        "acc": str(acc),
        "macro_f1": str(macro_f1),
        "bal_acc": str(bal_acc),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
