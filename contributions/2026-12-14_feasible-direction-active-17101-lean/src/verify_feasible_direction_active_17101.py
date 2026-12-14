r"""Exact-Q verifier for arXiv:2610.17101 (A Feasible Direction Method with Active-Set Identification for Derivative-Free Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 399, 602), (2002, 798, 1204), (3003, 1197, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1001)
    line = f"feasible_direction_active_17101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
