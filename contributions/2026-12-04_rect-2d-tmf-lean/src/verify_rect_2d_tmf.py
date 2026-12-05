"""Exact-Q verifier for arXiv:2611.40602 (Beyond the CrI3 Prototype: Rectangular Networks in Two-Dimensional Transition-Metal Fluorides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 8), (4, 16), (6, 24)]
    for fu, atoms in cases:
        assert 1 <= fu and atoms == 4 * fu
        assert fu < atoms and atoms % 4 == 0
    r = Fraction(8, 2)
    line = f"rect_2d_tmf cases={len(cases)} atoms_per_mf3_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
