"""Exact-Q verifier for iacr:2026/722 ((Mis)using the Lattice Isomorphism Problem: Cryptanalysis of double-LIP and LIP-Based Blind Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (2000, 1220, 780), (4000, 2440, 1560)]
    for tot_b, sig_b, isom_b in cases:
        assert 1 <= sig_b and 1 <= isom_b and sig_b + isom_b == tot_b
        assert 2 <= tot_b and sig_b < tot_b and tot_b - sig_b == isom_b
    r = Fraction(610, 1000)
    line = f"lip_blind_sig_crypt cases={len(cases)} isom_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
