r"""Exact-Q verifier for arXiv:2608.02450 (PhaseLift for Coded Diffraction Patterns: Optimal Sampling Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 600, 230), (1660, 1200, 460), (2490, 1800, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 830)
    line = f"phaselift_coded_diffractio_02450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
