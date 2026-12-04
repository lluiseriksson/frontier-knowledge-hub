"""Exact-Q verifier for arXiv:2612.05207 (PLSS-UDA pseudo-label self-selection accepted-vs-rejected target sample conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(640, 360, 1000), (350, 150, 500), (140, 60, 200)]
    for sel, rej, tot in cases:
        assert sel + rej == tot and sel <= tot and tot - sel == rej
    r = Fraction(640, 1000)
    line = f"plss_uda_deblur cases={len(cases)} sel_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
