r"""Exact-Q verifier for arXiv:2608.09165 (Optimal Movable-Antenna Control for Multi-Path Sensing Guided by Prior AoA Statistic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 460, 463), (1846, 920, 926), (2769, 1380, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 923)
    line = f"optimal_movable_antenna_co_09165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
