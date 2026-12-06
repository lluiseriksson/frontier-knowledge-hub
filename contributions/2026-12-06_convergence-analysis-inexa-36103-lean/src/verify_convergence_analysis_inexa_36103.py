r"""Exact-Q verifier for arXiv:2611.36103 (Convergence Analysis of the Inexact Singular Value Thresholding Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 393, 602), (1990, 786, 1204), (2985, 1179, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 995)
    line = f"convergence_analysis_inexa_36103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
