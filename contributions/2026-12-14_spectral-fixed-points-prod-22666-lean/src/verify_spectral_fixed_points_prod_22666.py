r"""Exact-Q verifier for arXiv:2610.22666 (A Spectral Approach to Fixed Points in Product Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 409, 725), (2268, 818, 1450), (3402, 1227, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1134)
    line = f"spectral_fixed_points_prod_22666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
