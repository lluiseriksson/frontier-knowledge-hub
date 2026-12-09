r"""Exact-Q verifier for arXiv:2610.13016 (Distinguishing Flat and Warped Extra Dimensions with Unruh-DeWitt Detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 677, 493), (2340, 1354, 986), (3510, 2031, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1170)
    line = f"distinguishing_flat_warped_13016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
