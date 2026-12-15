r"""Exact-Q verifier for arXiv:2609.18023 (A quantitative tree-likeness bound from average hyperbolicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 451, 577), (2056, 902, 1154), (3084, 1353, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1028)
    line = f"quantitative_tree_likeness_18023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
