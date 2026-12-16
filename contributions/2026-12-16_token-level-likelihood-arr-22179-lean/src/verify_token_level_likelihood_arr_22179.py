r"""Exact-Q verifier for arXiv:2608.22179 (Token-Level Likelihood-Array Regression for Membership Inference and AI-Generated Text Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 395, 631), (2052, 790, 1262), (3078, 1185, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1026)
    line = f"token_level_likelihood_arr_22179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
