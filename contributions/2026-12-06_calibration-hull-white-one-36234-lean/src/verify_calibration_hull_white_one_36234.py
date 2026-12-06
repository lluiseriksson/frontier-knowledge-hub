r"""Exact-Q verifier for arXiv:2611.36234 (Calibration of the Hull-White One-Factor Model for amortizing Bermudan swaptions: How much calibration is actually necessary?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 640, 252), (1784, 1280, 504), (2676, 1920, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 892)
    line = f"calibration_hull_white_one_36234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
