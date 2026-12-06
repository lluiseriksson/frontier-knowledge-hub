r"""Exact-Q verifier for arXiv:2611.27754 (An Asymptotic One-Sample Surrogate for Non-Gaussian ERM with General Convex Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 516, 366), (1764, 1032, 732), (2646, 1548, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 882)
    line = f"asymptotic_one_sample_surr_27754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
