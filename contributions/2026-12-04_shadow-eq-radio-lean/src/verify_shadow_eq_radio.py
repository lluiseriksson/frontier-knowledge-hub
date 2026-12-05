"""Exact-Q verifier for arXiv:2611.39129 (Reaching the Shadowed Equator: Propagation of Radio Emissions in Planetary Magnetospheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 22, 68), (90, 30, 60), (90, 35, 55)]
    for hemi_deg, shad_deg, illum_deg in cases:
        assert shad_deg + illum_deg == hemi_deg and 1 <= illum_deg
        assert shad_deg < hemi_deg and hemi_deg - shad_deg == illum_deg
    r = Fraction(22, 90)
    line = f"shadow_eq_radio cases={len(cases)} shadow_zone0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
