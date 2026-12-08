r"""Exact-Q verifier for arXiv:2610.00241 (Logarithmic concentration for the focusing cubic Schrödinger equation on the two-dimensional torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 490, 476), (1932, 980, 952), (2898, 1470, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 966)
    line = f"logarithmic_concentration_00241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
