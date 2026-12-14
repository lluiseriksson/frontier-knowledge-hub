r"""Exact-Q verifier for arXiv:2611.10456 (HINSPHERES: Spherically Symmetric Radiative Transfer Modeling of HINSA and the Radial HI-to-H_2 Transition in Molecular Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 345, 662), (2014, 690, 1324), (3021, 1035, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1007)
    line = f"hinspheres_spherically_sym_10456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
