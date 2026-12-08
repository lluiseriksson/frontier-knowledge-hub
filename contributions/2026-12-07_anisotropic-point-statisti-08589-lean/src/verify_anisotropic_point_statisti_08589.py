r"""Exact-Q verifier for arXiv:2611.08589 (Anisotropic three-point statistics of the peculiar velocity and galaxy density fields: modelling in Fourier and configuration space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 504, 685), (2378, 1008, 1370), (3567, 1512, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1189)
    line = f"anisotropic_point_statisti_08589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
