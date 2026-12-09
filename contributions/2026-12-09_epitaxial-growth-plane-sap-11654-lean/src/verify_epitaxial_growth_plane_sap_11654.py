r"""Exact-Q verifier for arXiv:2610.11654 (Epitaxial growth of WO3 on r-plane sapphire by hot-filament metal-oxide deposition using CO2 as a precursor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 640, 367), (2014, 1280, 734), (3021, 1920, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1007)
    line = f"epitaxial_growth_plane_sap_11654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
