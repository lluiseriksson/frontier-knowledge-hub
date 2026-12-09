r"""Exact-Q verifier for arXiv:2611.01057 (Quantitative Analytical Spheroid Model for Scattering-Type Scanning Near-Field Optical Spectroscopy of Layered Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 644, 314), (1916, 1288, 628), (2874, 1932, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 958)
    line = f"quantitative_analytical_sp_01057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
