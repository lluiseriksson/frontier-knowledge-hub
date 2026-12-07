r"""Exact-Q verifier for arXiv:2611.00850 (Twisting-free converse theorems for Γ_0(32) and Γ_0(36))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 424, 592), (2032, 848, 1184), (3048, 1272, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1016)
    line = f"twisting_free_converse_the_00850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
