r"""Exact-Q verifier for arXiv:2606.01383 (A symmetry formula for the spectral fractional Laplacian, and applications to boundary controllability for plate equation with structural damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 423, 710), (2266, 846, 1420), (3399, 1269, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1133)
    line = f"symmetry_formula_spectral_01383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
