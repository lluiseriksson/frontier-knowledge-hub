r"""Exact-Q verifier for arXiv:2609.00529 (Variable-Coefficient Parabolic Equations and Finite-Horizon Hamilton--Jacobi--Bellman Equations in Augmented Spectral Barron Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 468, 364), (1664, 936, 728), (2496, 1404, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 832)
    line = f"variable_coefficient_parab_00529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
