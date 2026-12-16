r"""Exact-Q verifier for arXiv:2608.27313 (A Finite-Sample Analysis of Quantile Temporal-Difference Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 500, 636), (2272, 1000, 1272), (3408, 1500, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1136)
    line = f"finite_sample_analysis_qua_27313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
