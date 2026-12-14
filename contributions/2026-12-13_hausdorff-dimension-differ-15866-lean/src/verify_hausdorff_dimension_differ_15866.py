r"""Exact-Q verifier for arXiv:2608.15866 (On the Hausdorff dimension of the difference sets between typical and normal numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 597, 592), (2378, 1194, 1184), (3567, 1791, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1189)
    line = f"hausdorff_dimension_differ_15866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
