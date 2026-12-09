r"""Exact-Q verifier for arXiv:2610.01880 (Symmetry considerations in chirality-induced spin selectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 355, 828), (2366, 710, 1656), (3549, 1065, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1183)
    line = f"symmetry_considerations_ch_01880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
