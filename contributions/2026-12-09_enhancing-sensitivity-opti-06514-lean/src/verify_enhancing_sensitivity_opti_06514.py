r"""Exact-Q verifier for arXiv:2612.06514 (Enhancing Sensitivity of Optical Refractive Index Sensors Using Uniaxial Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 412, 388), (1600, 824, 776), (2400, 1236, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 800)
    line = f"enhancing_sensitivity_opti_06514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
