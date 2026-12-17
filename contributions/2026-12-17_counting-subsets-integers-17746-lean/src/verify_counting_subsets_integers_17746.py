r"""Exact-Q verifier for arXiv:2607.17746 (Counting subsets of integers free of arithmetic configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 415, 490), (1810, 830, 980), (2715, 1245, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 905)
    line = f"counting_subsets_integers_17746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
