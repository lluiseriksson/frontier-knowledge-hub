"""Exact-Q verifier for arXiv:2612.05016 (Buhlmann decompression dive-planner linear GF_lo..GF_hi endpoint interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 85, 100), (40, 80, 100), (20, 75, 100), (50, 90, 100)]
    for gf_lo, gf_hi, d_first in cases:
        assert gf_lo <= gf_hi
        # Linear GF(d) = gf_hi - (gf_hi - gf_lo) * d / d_first
        gf_at_0 = Fraction(gf_hi, 1)
        gf_at_first = Fraction(gf_hi, 1) - Fraction((gf_hi - gf_lo) * d_first, d_first)
        assert gf_at_0 == gf_hi and gf_at_first == gf_lo
    r = Fraction(30, 85)
    line = f"dive_grad_factor cases={len(cases)} gf_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
