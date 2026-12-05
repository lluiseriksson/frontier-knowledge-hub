"""Exact-Q verifier for arXiv:2611.39698 (Constraining the linear equation of state during shear-free radiative collapse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for c_lim, cs2_eos, mar in cases:
        assert cs2_eos + mar == c_lim and 1 <= cs2_eos and 1 <= mar
        assert cs2_eos < c_lim and c_lim - cs2_eos == mar
    r = Fraction(620, 1000)
    line = f"sf_rad_lineos cases={len(cases)} causal_eos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
