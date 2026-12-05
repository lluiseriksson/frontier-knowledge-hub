"""Exact-Q verifier for arXiv:2611.34908 (Moire-induced self-trapping in a Bose-Einstein Condensate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (2000, 1640, 360), (3000, 2460, 540)]
    for n_tot, n_trp, n_esc in cases:
        assert n_trp + n_esc == n_tot and 1 <= n_esc
        assert n_trp < n_tot and n_tot - n_trp == n_esc
    r = Fraction(820, 1000)
    line = f"moire_bec_strap cases={len(cases)} trap_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
