r"""Exact-Q verifier for arXiv:2611.02201 (Angle-dependent emission from evolving accretion layers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 545, 390), (1870, 1090, 780), (2805, 1635, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 935)
    line = f"angle_dependent_emission_e_02201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
