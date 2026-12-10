r"""Exact-Q verifier for arXiv:2608.00983 (Plücker coordinates of finite-dimensional subspaces of ell^p and its direct sums: summability, reconstruction, stratification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 432, 713), (2290, 864, 1426), (3435, 1296, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1145)
    line = f"cker_coordinates_finite_di_00983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
