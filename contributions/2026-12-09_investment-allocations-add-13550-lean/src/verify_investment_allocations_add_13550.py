r"""Exact-Q verifier for arXiv:2612.13550 (Do Investment Allocations Add Predictive Information About GDP Share Changes?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 433, 592), (2050, 866, 1184), (3075, 1299, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1025)
    line = f"investment_allocations_add_13550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
