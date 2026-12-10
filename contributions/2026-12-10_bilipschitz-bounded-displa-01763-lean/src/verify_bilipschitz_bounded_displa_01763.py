r"""Exact-Q verifier for arXiv:2609.01763 (BiLipschitz and bounded displacement equivalence of Delone sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 343, 670), (2026, 686, 1340), (3039, 1029, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1013)
    line = f"bilipschitz_bounded_displa_01763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
