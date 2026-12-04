#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01739 (PhantomGate compute-matched ROI & Dice/IoU)."""
import hashlib
from fractions import Fraction

def main() -> None:
    acc_teacher = Fraction(81, 100)
    acc_student = Fraction(84, 100)
    acc_matched = Fraction(85, 100)
    apparent = acc_student - acc_teacher
    true_roi = acc_student - acc_matched
    assert apparent == Fraction(3, 100)
    assert true_roi == Fraction(-1, 100)
    assert true_roi == apparent - (acc_matched - acc_teacher)
    # Dice >= IoU across segmentation confusion counts
    for tp, fp, fn in [(80, 10, 15), (95, 3, 2), (50, 25, 25), (10, 0, 0)]:
        dice = Fraction(2 * tp, 2 * tp + fp + fn)
        iou = Fraction(tp, tp + fp + fn)
        assert dice >= iou
    lines = [f"apparent={apparent} true_roi={true_roi} dice_80={Fraction(160, 185)} iou_80={Fraction(80, 105)}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
