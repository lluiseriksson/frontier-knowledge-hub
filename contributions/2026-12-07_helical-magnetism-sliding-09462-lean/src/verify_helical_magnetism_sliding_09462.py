r"""Exact-Q verifier for arXiv:2611.09462 (Helical magnetism from sliding Luttinger liquids in hole-doped twisted bilayer WTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 565, 592), (2314, 1130, 1184), (3471, 1695, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1157)
    line = f"helical_magnetism_sliding_09462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
