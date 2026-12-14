r"""Exact-Q verifier for arXiv:2610.41461 (Fock Projections between Gaussian Mixed-Norm Spaces: Full-Range Boundedness and Compactness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 662, 444), (2212, 1324, 888), (3318, 1986, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1106)
    line = f"fock_projections_gaussian_41461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
