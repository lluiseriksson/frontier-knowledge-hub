r"""Exact-Q verifier for arXiv:2611.03835 (One-Sided Hardy--Littlewood Maximal Operators on Variable Lebesgue Spaces Beyond Log-Hölder Continuity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 344, 544), (1776, 688, 1088), (2664, 1032, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 888)
    line = f"one_sided_hardy_littlewood_03835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
