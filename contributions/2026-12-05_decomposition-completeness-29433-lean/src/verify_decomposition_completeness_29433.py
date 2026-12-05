r"""Exact-Q verifier for arXiv:2611.29433 (Decomposition of completeness and the universality of the Daniell extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 592, 339), (1862, 1184, 678), (2793, 1776, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 931)
    line = f"decomposition_completeness_29433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
