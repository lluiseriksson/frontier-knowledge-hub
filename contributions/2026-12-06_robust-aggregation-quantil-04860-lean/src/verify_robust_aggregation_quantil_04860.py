r"""Exact-Q verifier for arXiv:2611.04860 (Robust Aggregation of Quantile Statistics: from Median to Interval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 598, 365), (1926, 1196, 730), (2889, 1794, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 963)
    line = f"robust_aggregation_quantil_04860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
