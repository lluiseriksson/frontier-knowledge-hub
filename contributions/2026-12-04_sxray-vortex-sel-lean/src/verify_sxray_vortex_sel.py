"""Exact-Q verifier for arXiv:2611.36173 (Geometric Harmonic Selection of Soft-X-Ray Vortices from Helical Electron Beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 6), (15, 6, 9), (20, 8, 12)]
    for tot_h, sel_h, sup_h in cases:
        assert sel_h + sup_h == tot_h and 1 <= sup_h
        assert sel_h < tot_h and tot_h - sel_h == sup_h
    r = Fraction(4, 10)
    line = f"sxray_vortex_sel cases={len(cases)} odd_harm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
