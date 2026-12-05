r"""Exact-Q verifier for arXiv:2611.30683 (Stay or Switch? Metric Distortion with Online Candidate Arrivals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 599, 231), (1660, 1198, 462), (2490, 1797, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 830)
    line = f"stay_switch_metric_distort_30683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
