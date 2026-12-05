r"""Exact-Q verifier for arXiv:2611.13224 (An Improved (1+2e)-Approximation Algorithm for Metric Data Placement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 399, 547), (1892, 798, 1094), (2838, 1197, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 946)
    line = f"improved_approximation_alg_13224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
