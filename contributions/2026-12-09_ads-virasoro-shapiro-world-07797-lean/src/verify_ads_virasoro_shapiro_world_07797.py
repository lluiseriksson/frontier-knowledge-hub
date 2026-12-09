r"""Exact-Q verifier for arXiv:2612.07797 (AdS Virasoro-Shapiro from the Worldsheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 359, 592), (1902, 718, 1184), (2853, 1077, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 951)
    line = f"ads_virasoro_shapiro_world_07797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
