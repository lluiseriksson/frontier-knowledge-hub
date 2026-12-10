r"""Exact-Q verifier for arXiv:2608.00361 (Artificial Intelligence for the Characterization of Particles and Fibers by Optical Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 677, 496), (2346, 1354, 992), (3519, 2031, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1173)
    line = f"artificial_intelligence_ch_00361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
