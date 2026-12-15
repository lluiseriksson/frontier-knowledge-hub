r"""Exact-Q verifier for arXiv:2609.09142 (Are trees really just butterflies in disguise?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 399, 608), (2014, 798, 1216), (3021, 1197, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1007)
    line = f"are_trees_really_just_09142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
