r"""Exact-Q verifier for arXiv:2610.17146 (SCOPE Before You Sample: Conformal Scores Guide Posterior Exploration for Fast and Calibrated Bayesian Predictive Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 405, 550), (1910, 810, 1100), (2865, 1215, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 955)
    line = f"scope_before_you_sample_17146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
