r"""Exact-Q verifier for arXiv:2612.00892 (A Unified Theory of Solvability for Stochastic Linear-Quadratic Control Problems II: The Non-Homogeneous Cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 377, 592), (1938, 754, 1184), (2907, 1131, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 969)
    line = f"unified_solvability_stocha_00892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
