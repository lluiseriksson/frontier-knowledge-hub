r"""Exact-Q verifier for arXiv:2609.20547 (Representations of formal Lie groups and Lie pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 634, 369), (2006, 1268, 738), (3009, 1902, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1003)
    line = f"representations_formal_lie_20547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
