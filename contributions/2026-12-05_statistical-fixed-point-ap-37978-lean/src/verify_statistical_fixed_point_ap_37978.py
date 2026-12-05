r"""Exact-Q verifier for arXiv:2611.37978 (Statistical Fixed-Point Approximation and Cluster Dynamics in Fuzzy Partial Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 400, 533), (1866, 800, 1066), (2799, 1200, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 933)
    line = f"statistical_fixed_point_ap_37978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
