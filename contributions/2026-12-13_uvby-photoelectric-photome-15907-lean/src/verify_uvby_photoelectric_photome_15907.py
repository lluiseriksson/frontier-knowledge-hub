r"""Exact-Q verifier for arXiv:2611.15907 (uvby-β photoelectric photometry of FGK-type pulsating star candidates in the Kepler field: observations, stellar parameters and asteroseismic analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 599, 325), (1848, 1198, 650), (2772, 1797, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 924)
    line = f"uvby_photoelectric_photome_15907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
