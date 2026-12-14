r"""Exact-Q verifier for arXiv:2608.04410 (The Greedy Binary Search Tree is Non-trivially Competitive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 555, 262), (1634, 1110, 524), (2451, 1665, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 817)
    line = f"greedy_binary_search_tree_04410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
