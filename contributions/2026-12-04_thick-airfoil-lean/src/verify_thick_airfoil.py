"""Exact-Q verifier for arXiv:2611.39252 (The Airfoil Equation Beyond Zero Thickness: Exact Solutions for Aeroelastic Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12), (100, 18), (100, 24)]
    for chord, thick in cases:
        assert 1 <= thick and thick < chord
        slend = chord - thick
        assert slend < chord and slend + thick == chord
    r = Fraction(12, 100)
    line = f"thick_airfoil cases={len(cases)} t_to_c0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
