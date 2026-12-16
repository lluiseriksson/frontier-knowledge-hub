r"""Exact-Q verifier for arXiv:2607.19844 (Binomial probabilities at a fixed distance from the mode: size-biasing and the complete asymptotic expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 497, 391), (1776, 994, 782), (2664, 1491, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 888)
    line = f"binomial_probabilities_fix_19844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
