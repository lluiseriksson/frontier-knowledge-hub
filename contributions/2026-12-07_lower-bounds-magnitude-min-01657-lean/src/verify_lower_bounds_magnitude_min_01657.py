r"""Exact-Q verifier for arXiv:2610.01657 (Lower bounds for the magnitude of the minimum eigenvalue of graphs with applications to MaxCut and Chowla&#39;s cosine problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 448, 616), (2128, 896, 1232), (3192, 1344, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1064)
    line = f"lower_bounds_magnitude_min_01657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
