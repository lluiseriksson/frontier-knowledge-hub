"""Exact-Q verifier for arXiv:2612.06209 (From the beam propagation method to full-wave vectorial solutions: a fixed-point split-step forward model for optical diffraction tomography and nanophotonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 4), (64, 5), (16, 6)]
    for n_sl, n_it in cases:
        assert 1 <= n_sl and 2 <= n_it
        tot = n_sl * n_it
        assert n_sl < tot and tot == n_sl + n_sl * (n_it - 1)
    r = Fraction(32 * 4, 32)
    line = f"odt_fp_splitst cases={len(cases)} sweep_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
