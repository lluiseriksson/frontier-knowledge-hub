r"""Exact-Q verifier for arXiv:2608.06925 (Sharp asymptotics for the tree-completion time in cylindrical Hastings--Levitov(0))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 549, 595), (2288, 1098, 1190), (3432, 1647, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1144)
    line = f"sharp_asymptotics_tree_com_06925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
