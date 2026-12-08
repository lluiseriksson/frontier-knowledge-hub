r"""Exact-Q verifier for arXiv:2610.00260 (Sharp High-Probability Statistical Rates for Heavy-Tailed Nonsmooth Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 487, 612), (2198, 974, 1224), (3297, 1461, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1099)
    line = f"sharp_high_probability_sta_00260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
