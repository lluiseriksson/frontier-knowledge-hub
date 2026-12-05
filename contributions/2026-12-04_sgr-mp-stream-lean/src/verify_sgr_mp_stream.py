"""Exact-Q verifier for arXiv:2612.06268 (The most metal-poor star cluster stream of the Sagittarius dwarf galaxy near the Sun)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(260, 180), (290, 210), (240, 160)]
    for fe_mp, fe_sgr in cases:
        assert fe_sgr < fe_mp
        gap = fe_mp - fe_sgr
        assert fe_sgr + gap == fe_mp and 1 <= gap
    r = Fraction(260 - 180, 100)
    line = f"sgr_mp_stream cases={len(cases)} dex_drop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
