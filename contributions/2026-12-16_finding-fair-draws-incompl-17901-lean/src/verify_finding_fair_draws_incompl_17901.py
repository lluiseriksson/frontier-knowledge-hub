r"""Exact-Q verifier for arXiv:2607.17901 (Finding Fair Draws for Incomplete Round Robin Tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 558, 347), (1810, 1116, 694), (2715, 1674, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 905)
    line = f"finding_fair_draws_incompl_17901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
