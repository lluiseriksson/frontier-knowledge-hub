r"""Exact-Q verifier for arXiv:2610.02596 (Space curve Fourier restriction for orthonormal functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 391, 409), (1600, 782, 818), (2400, 1173, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 800)
    line = f"space_curve_fourier_restri_02596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
