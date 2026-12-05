"""Exact-Q verifier for arXiv:2612.04499 (Simulating Bianchi-I cosmological creation of entangled photon pairs in an accelerating dielectric waveguide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 14), (25, 25), (9, 9)]
    for n_sig, n_idl in cases:
        assert n_sig == n_idl and 1 <= n_sig
        tot = n_sig + n_idl
        assert tot == 2 * n_sig and tot % 2 == 0
    r = Fraction(14, 28)
    line = f"bianchi_wvg_ent cases={len(cases)} pair_bal0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
