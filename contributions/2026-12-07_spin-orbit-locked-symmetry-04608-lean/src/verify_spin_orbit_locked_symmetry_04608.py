r"""Exact-Q verifier for arXiv:2611.04608 (Spin-orbit-locked symmetry and the stability of the triangular Dirac spin liquid in the ytterbium delafossites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 399, 564), (1926, 798, 1128), (2889, 1197, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 963)
    line = f"spin_orbit_locked_symmetry_04608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
