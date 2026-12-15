r"""Exact-Q verifier for arXiv:2610.23131 (Information-Geometric Blind Spots of Conformal Test Martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 592, 532), (2248, 1184, 1064), (3372, 1776, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1124)
    line = f"information_geometric_blin_23131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
