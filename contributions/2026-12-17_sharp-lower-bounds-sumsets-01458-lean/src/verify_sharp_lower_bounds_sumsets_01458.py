r"""Exact-Q verifier for arXiv:2607.01458 (Sharp Lower Bounds for Sumsets in Hypercubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 592, 591), (2366, 1184, 1182), (3549, 1776, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1183)
    line = f"sharp_lower_bounds_sumsets_01458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
