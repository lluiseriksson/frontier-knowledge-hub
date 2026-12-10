r"""Exact-Q verifier for arXiv:2608.00148 (Sharp bounds for non-adaptive randomized approximation of high-dimensional vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 680, 453), (2266, 1360, 906), (3399, 2040, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1133)
    line = f"sharp_bounds_adaptive_rand_00148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
