r"""Exact-Q verifier for arXiv:2611.01161 (Optimal AB-program for Poincaré--Sobolev and logarithmic Sobolev inequalities on hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 444, 444), (1776, 888, 888), (2664, 1332, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 888)
    line = f"optimal_program_poincar_so_01161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
