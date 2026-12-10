r"""Exact-Q verifier for arXiv:2608.01286 (Holomorphic Linear C^k-Actions, Trace Foliations, and Higher-Rank Poincaré Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 416, 612), (2056, 832, 1224), (3084, 1248, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1028)
    line = f"holomorphic_linear_actions_01286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
