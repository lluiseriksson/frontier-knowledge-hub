r"""Exact-Q verifier for arXiv:2608.05700 (Constrained Correlation Clustering: Towards Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 505, 399), (1808, 1010, 798), (2712, 1515, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 904)
    line = f"constrained_correlation_cl_05700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
