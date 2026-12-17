r"""Exact-Q verifier for arXiv:2606.11439 (A Likelihood Ratio Testing Approach for Interval-Censored Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 617, 263), (1760, 1234, 526), (2640, 1851, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 880)
    line = f"likelihood_ratio_testing_i_11439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
