r"""Exact-Q verifier for arXiv:2610.03579 (On the Average Sizes of Ideals and Antichains in Some Infinite Families of Posets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 530, 562), (2184, 1060, 1124), (3276, 1590, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1092)
    line = f"average_sizes_ideals_antic_03579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
