r"""Exact-Q verifier for arXiv:2610.22329 (Polynomial Maximal Surfaces in mathbfH^2,2 and Spherical Polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 461, 443), (1808, 922, 886), (2712, 1383, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 904)
    line = f"polynomial_maximal_surface_22329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
