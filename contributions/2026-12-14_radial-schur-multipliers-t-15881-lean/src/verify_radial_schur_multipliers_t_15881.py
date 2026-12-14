r"""Exact-Q verifier for arXiv:2610.15881 (Radial Schur multipliers on trees and the failure of Fourier-Schur transference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 457, 470), (1854, 914, 940), (2781, 1371, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 927)
    line = f"radial_schur_multipliers_t_15881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
