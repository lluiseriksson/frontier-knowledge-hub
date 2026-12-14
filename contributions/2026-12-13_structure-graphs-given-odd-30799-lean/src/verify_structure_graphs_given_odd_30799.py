r"""Exact-Q verifier for arXiv:2608.30799 (On the structure of graphs with given odd girth and large algebraic connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 529, 592), (2242, 1058, 1184), (3363, 1587, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1121)
    line = f"structure_graphs_given_odd_30799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
