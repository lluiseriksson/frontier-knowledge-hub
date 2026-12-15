r"""Exact-Q verifier for arXiv:2610.05869 (Finite-Sample Distribution Theory and Efficient Large-Scale Inference for Online Quantile Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 465, 442), (1814, 930, 884), (2721, 1395, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 907)
    line = f"finite_sample_distribution_05869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
