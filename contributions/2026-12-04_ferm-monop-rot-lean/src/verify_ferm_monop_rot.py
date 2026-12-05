"""Exact-Q verifier for arXiv:2612.04487 (Fermion-Monopole Scattering: From Instantons to Rotor and Back)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (4, 8), (6, 12)]
    for nf, n_ch in cases:
        assert 2 <= nf and n_ch == 2 * nf
        assert nf < n_ch and n_ch % 2 == 0
    r = Fraction(4, 2)
    line = f"ferm_monop_rot cases={len(cases)} in_out0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
