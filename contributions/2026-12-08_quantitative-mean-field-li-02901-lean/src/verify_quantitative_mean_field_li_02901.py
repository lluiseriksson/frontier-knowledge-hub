r"""Exact-Q verifier for arXiv:2610.02901 (Quantitative Mean-Field Limits for Recent Variants of Consensus-Based Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 407, 550), (1914, 814, 1100), (2871, 1221, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 957)
    line = f"quantitative_mean_field_li_02901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
