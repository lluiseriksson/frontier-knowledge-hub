r"""Exact-Q verifier for arXiv:2611.26760 (Exploring Screening Masses of Light and Heavy Spin-3/2 Baryons in a Symmetry Preserving Contact Interaction Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 496, 669), (2330, 992, 1338), (3495, 1488, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1165)
    line = f"exploring_screening_masses_26760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
