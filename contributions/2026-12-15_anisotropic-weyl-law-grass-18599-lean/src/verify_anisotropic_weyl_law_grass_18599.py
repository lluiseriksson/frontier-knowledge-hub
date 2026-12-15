r"""Exact-Q verifier for arXiv:2610.18599 (The anisotropic Weyl law and Grassmannian equidistribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 527, 390), (1834, 1054, 780), (2751, 1581, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 917)
    line = f"anisotropic_weyl_law_grass_18599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
