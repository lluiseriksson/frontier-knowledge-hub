"""Exact-Q verifier for arXiv:2612.03656 (MedInstructBench temporal step IoU bounds)."""
import hashlib
from fractions import Fraction

def main():
    lp, lg, inter = 24, 30, 18
    union = lp + lg - inter
    tiou = Fraction(inter, union)
    assert union == 36 and tiou == Fraction(1, 2)
    assert Fraction(0, 1) <= tiou <= Fraction(1, 1)
    line = f"lp={lp} lg={lg} inter={inter} union={union} tIoU={tiou}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
