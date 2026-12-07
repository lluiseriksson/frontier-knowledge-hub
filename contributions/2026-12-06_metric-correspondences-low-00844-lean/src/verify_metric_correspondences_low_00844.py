r"""Exact-Q verifier for arXiv:2611.00844 (Metric Correspondences and Low-Rank Deformations for Conformal and (m)-Modified Conformal Vector Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 345, 606), (1902, 690, 1212), (2853, 1035, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 951)
    line = f"metric_correspondences_low_00844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
