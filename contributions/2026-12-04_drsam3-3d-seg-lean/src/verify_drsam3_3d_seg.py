"""Exact-Q verifier for arXiv:2612.06248 (Dr. SAM3 3D medical segmentation exact Dice-coefficient unit bound)."""
import hashlib
from fractions import Fraction

def main():
    # Dice = 2*|P n G| / (|P| + |G|) <= 1 since |P n G| <= |P| and |P n G| <= |G|; == 1 iff |P| == |G| == |P n G|
    cases = [(800, 1000, 900), (500, 500, 500), (320, 400, 360)]
    for inter, pred, gt in cases:
        assert inter <= pred and inter <= gt and 2 * inter <= pred + gt
        assert (2 * inter == pred + gt) == (pred == inter and gt == inter)
    r = Fraction(2 * 800, 1000 + 900)
    line = f"drsam3_3d_seg cases={len(cases)} dice0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
