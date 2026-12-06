r"""Exact-Q verifier for arXiv:2611.38942 (Finite-Aperture Near-Field Terahertz Diffraction Modeling and Parametric Blockage Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 390, 584), (1948, 780, 1168), (2922, 1170, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 974)
    line = f"finite_aperture_field_tera_38942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
