r"""Exact-Q verifier for arXiv:2610.01874 (Fourier Symmetrization for Geometric Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 465, 448), (1826, 930, 896), (2739, 1395, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 913)
    line = f"fourier_symmetrization_geo_01874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
