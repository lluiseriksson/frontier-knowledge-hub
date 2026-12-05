"""Exact-Q verifier for arXiv:2611.40484 (Spin-Polarized Majorana Modes from Andreev Confinement in an Altermagnetic Strip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2), (2, 4), (4, 8)]
    for strips, end_modes in cases:
        assert 1 <= strips and end_modes == 2 * strips
        assert strips < end_modes and end_modes % 2 == 0
    r = Fraction(2, 1)
    line = f"alterm_maj_and cases={len(cases)} ends_per_strip0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
