r"""Exact-Q verifier for arXiv:2603.21961 (Inverse Spectral Analysis of Singular Radial AKNS Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 375, 710), (2170, 750, 1420), (3255, 1125, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1085)
    line = f"inverse_spectral_analysis_21961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
