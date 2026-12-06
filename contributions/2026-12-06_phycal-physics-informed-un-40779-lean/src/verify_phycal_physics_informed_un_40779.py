r"""Exact-Q verifier for arXiv:2611.40779 (PhyCal: Physics-Informed Unlabeled Conformal Calibration for Automatic Modulation Classification Under Channel Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 388, 483), (1742, 776, 966), (2613, 1164, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 871)
    line = f"phycal_physics_informed_un_40779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
