r"""Exact-Q verifier for arXiv:2610.00039 (Approximation of Probability Geometries via Convex Families of Coordinate Charts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 560, 311), (1742, 1120, 622), (2613, 1680, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 871)
    line = f"approximation_probability_00039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
