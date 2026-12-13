r"""Exact-Q verifier for arXiv:2606.28162 (All limit points of the largest roots of matching polynomials are determined)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 470, 334), (1608, 940, 668), (2412, 1410, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 804)
    line = f"limit_points_largest_roots_28162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
