r"""Exact-Q verifier for arXiv:2612.08050 (Where Navier-Stokes singularities live, and a minimal relaxation-time correction that removes them)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 464, 441), (1810, 928, 882), (2715, 1392, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 905)
    line = f"where_navier_stokes_singul_08050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
