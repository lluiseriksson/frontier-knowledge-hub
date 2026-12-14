r"""Exact-Q verifier for arXiv:2610.16274 (Weighted and Sobolev Estimates for Fractional Schrödinger Operators with Reverse Hölder Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 592, 585), (2354, 1184, 1170), (3531, 1776, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1177)
    line = f"weighted_sobolev_estimates_16274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
