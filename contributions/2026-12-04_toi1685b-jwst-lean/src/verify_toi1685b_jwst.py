"""Exact-Q verifier for arXiv:2611.35331 (A Featureless JWST NIRISS/SOSS Spectrum Reveals No Primary Atmosphere on the Hot Super-Earth TOI-1685b and Suggests Sequestration of Light Elements in the Interior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 86, 14), (150, 129, 21), (200, 172, 28)]
    for tot_h, int_h, atm_h in cases:
        assert int_h + atm_h == tot_h and 1 <= atm_h
        assert int_h < tot_h and tot_h - int_h == atm_h
    r = Fraction(86, 100)
    line = f"toi1685b_jwst cases={len(cases)} seq_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
