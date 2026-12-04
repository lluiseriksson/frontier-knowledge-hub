#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01194 (LiSC small-lesion vanishing under flat Dice)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # 1.98M -> 0.12M compression ratio check
    comp_ratio = Fraction(198, 12)
    assert comp_ratio == Fraction(33, 2)
    # Large lesions = 2000 voxels (100% recalled), small lesions = 60 voxels (0% recalled)
    vL, vS = 2000, 60
    dsc_full = Fraction(2 * (vL + vS), 2 * (vL + vS))
    dsc_vanished = Fraction(2 * vL, 2 * vL + vS)
    dsc_drop = dsc_full - dsc_vanished
    small_recall_drop = Fraction(1, 1) - Fraction(0, 1)
    assert dsc_vanished >= Fraction(40, 41)
    assert dsc_drop < Fraction(2, 100)  # < 0.02 drop while small-lesion recall drops by 1.00!
    lines = [
        f"comp_ratio={comp_ratio} dsc_vanished={dsc_vanished} dsc_drop={dsc_drop} small_recall_drop={small_recall_drop}"
    ]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
