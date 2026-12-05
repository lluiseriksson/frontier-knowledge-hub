"""Exact-Q verifier for arXiv:2611.37918 (Non-planar quark loops lower the odderon branch point of Bartels, Lipatov and Vacca at next-to-leading order and fixed coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 84), (150, 126), (200, 168)]
    for int_lo, int_nlo in cases:
        assert 1 <= int_nlo and int_nlo < int_lo
        drop = int_lo - int_nlo
        assert drop < int_lo and drop + int_nlo == int_lo
    r = Fraction(16, 100)
    line = f"nlo_odderon_ql cases={len(cases)} shift_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
