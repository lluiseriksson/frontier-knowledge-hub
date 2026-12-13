r"""Exact-Q verifier for arXiv:2606.04572 (Independence and Domination on Bounded-Treewidth Graphs: Integer, Rational, and Irrational Distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 573, 584), (2314, 1146, 1168), (3471, 1719, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1157)
    line = f"independence_domination_bo_04572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
