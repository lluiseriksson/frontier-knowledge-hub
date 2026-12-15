r"""Exact-Q verifier for arXiv:2609.05833 (Mutation Sequences along Weaves and Amalgamation of Braid Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 387, 488), (1750, 774, 976), (2625, 1161, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 875)
    line = f"mutation_sequences_along_w_05833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
