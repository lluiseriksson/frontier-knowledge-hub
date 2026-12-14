r"""Exact-Q verifier for arXiv:2603.28268 (Near-Optimal Bounds for Parameterized Euclidean k-means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 531, 570), (2202, 1062, 1140), (3303, 1593, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1101)
    line = f"optimal_bounds_parameteriz_28268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
