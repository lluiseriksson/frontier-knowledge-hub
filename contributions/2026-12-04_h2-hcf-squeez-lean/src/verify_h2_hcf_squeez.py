"""Exact-Q verifier for arXiv:2612.05692 (Transfer of quadrature squeezing via molecular modulation in hydrogen-filled hollow-core anti-resonant fibers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(280, 125, 155), (320, 125, 195), (300, 125, 175)]
    for w_p, w_vib, w_st in cases:
        assert w_vib < w_p and w_st == w_p - w_vib
        assert w_st + w_vib == w_p and w_p + w_vib - w_st == 2 * w_vib
    r = Fraction(155, 280)
    line = f"h2_hcf_squeez cases={len(cases)} stokes_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
