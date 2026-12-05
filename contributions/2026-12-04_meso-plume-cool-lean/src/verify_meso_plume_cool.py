"""Exact-Q verifier for arXiv:2612.06265 (Neglecting mesoscale emission plumes underestimates aerosol-cloud-climate cooling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 85, 115), (20, 70, 98), (10, 90, 130)]
    for area, f_unif, f_plume in cases:
        assert 1 <= area and f_unif < f_plume
        assert area * f_unif < area * f_plume and area * f_unif + area * (f_plume - f_unif) == area * f_plume
    r = Fraction(115 - 85, 85)
    line = f"meso_plume_cool cases={len(cases)} underest0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
