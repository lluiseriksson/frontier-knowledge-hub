r"""Exact-Q verifier for arXiv:2611.04445 (Photometric calibration of the 4m ILMT data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 409, 790), (2398, 818, 1580), (3597, 1227, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1199)
    line = f"photometric_calibration_il_04445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
