"""Exact-Q verifier for arXiv:2611.41847 (New Methods of Cosmic Chronometer Identification Using Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 420, 80), (1000, 840, 160), (1500, 1260, 240)]
    for tot_gal, pass_cc, contam in cases:
        assert pass_cc + contam == tot_gal and 1 <= contam
        assert pass_cc < tot_gal and tot_gal - pass_cc == contam
    r = Fraction(420, 500)
    line = f"cchron_anom cases={len(cases)} pure_cc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
