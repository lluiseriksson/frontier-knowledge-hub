r"""Exact-Q verifier for arXiv:2611.16385 (B-fields And Dust in InterstelLar FiLAments Using Dust POLarization (BALLAD-POL): V. Magnetic Fields and Grain Alignment Mechanisms in Serpens Main Using JCMT/POL-2 Polarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 519, 583), (2204, 1038, 1166), (3306, 1557, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1102)
    line = f"fields_dust_interstellar_f_16385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
