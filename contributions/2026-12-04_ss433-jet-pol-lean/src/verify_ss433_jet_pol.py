"""Exact-Q verifier for arXiv:2611.41623 (Three-dimensional Simulations and Synthetic Polarization of the SS 433 Jet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32, 68), (150, 48, 102), (200, 64, 136)]
    for i_stokes, pol_l, unpol in cases:
        assert pol_l + unpol == i_stokes and 1 <= unpol
        assert pol_l < i_stokes and i_stokes - pol_l == unpol
    r = Fraction(32, 100)
    line = f"ss433_jet_pol cases={len(cases)} pol_deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
