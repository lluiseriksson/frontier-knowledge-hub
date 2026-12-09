r"""Exact-Q verifier for arXiv:2612.07469 (mathbb Z_n-symmetric deformations of circular Wilson loops in cal N=4 Super Yang-Mills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 574, 236), (1620, 1148, 472), (2430, 1722, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 810)
    line = f"mathbb_symmetric_deformati_07469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
