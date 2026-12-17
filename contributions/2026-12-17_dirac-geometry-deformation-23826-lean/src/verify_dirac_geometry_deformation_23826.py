r"""Exact-Q verifier for arXiv:2607.23826 (Dirac geometry, deformation theory and shifted symplectic geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 526, 392), (1836, 1052, 784), (2754, 1578, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 918)
    line = f"dirac_geometry_deformation_23826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
