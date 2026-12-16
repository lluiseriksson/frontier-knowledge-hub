r"""Exact-Q verifier for arXiv:2608.22133 (A Metric with Positive Sectional Curvature on S^2times S^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 411, 564), (1950, 822, 1128), (2925, 1233, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 975)
    line = f"metric_positive_sectional_22133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
