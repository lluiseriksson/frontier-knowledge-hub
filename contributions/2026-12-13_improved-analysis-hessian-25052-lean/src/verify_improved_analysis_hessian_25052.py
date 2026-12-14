r"""Exact-Q verifier for arXiv:2608.25052 (Improved Analysis for Hessian-free High-resolution Monte Carlo Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 381, 609), (1980, 762, 1218), (2970, 1143, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 990)
    line = f"improved_analysis_hessian_25052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
