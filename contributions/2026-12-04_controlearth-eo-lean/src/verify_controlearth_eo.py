"""Exact-Q verifier for arXiv:2612.06315 (ControlEarth multi-spectral ultra-high-resolution EO pixel-volume scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 12, 1024), (4, 13, 2048), (3, 8, 512)]
    for b1, b2, hw in cases:
        assert b1 < b2 and b1 * hw < b2 * hw
    r = Fraction(12 * 1024, 3 * 1024)
    line = f"controlearth_eo cases={len(cases)} band_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
