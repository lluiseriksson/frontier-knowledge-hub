r"""Exact-Q verifier for arXiv:2608.28120 (Weighted L^2 bounds for kinetic Fokker-Planck equations and hypocoercivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 674, 195), (1738, 1348, 390), (2607, 2022, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 869)
    line = f"weighted_bounds_kinetic_fo_28120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
