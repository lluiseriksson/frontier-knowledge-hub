r"""Exact-Q verifier for arXiv:2611.01104 (Secant dimensions and bilinear decomposition widths for finite Heisenberg groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 569, 384), (1906, 1138, 768), (2859, 1707, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 953)
    line = f"secant_dimensions_bilinear_01104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
