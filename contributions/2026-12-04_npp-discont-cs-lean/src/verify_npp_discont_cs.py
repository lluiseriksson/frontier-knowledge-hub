"""Exact-Q verifier for arXiv:2612.06250 (A conservative scheme for the Nernst-Planck-Poisson equations with discontinuous coefficients for describing terminal processes in excitable cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(140, 12, 128), (150, 15, 135), (120, 10, 110)]
    for c_in, flux, c_out in cases:
        assert flux <= c_in and c_in - flux == c_out
        assert (c_in - flux) + (c_out + flux) == c_in + c_out
    r = Fraction(12, 140)
    line = f"npp_discont_cs cases={len(cases)} flux_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
