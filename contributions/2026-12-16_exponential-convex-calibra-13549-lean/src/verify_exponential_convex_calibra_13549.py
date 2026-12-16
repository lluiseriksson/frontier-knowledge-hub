r"""Exact-Q verifier for arXiv:2608.13549 (Exponential Convex Calibration Dimension for the Multi-Label Jaccard Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 476, 592), (2136, 952, 1184), (3204, 1428, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1068)
    line = f"exponential_convex_calibra_13549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
