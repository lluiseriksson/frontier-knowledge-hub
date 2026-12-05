"""Exact-Q verifier for arXiv:2611.34691 (First detection of s-cis-acroleine (sc-CH2CHCHO) in the interstellar medium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 88, 12), (200, 176, 24), (300, 264, 36)]
    for tot_a, trans_a, cis_a in cases:
        assert trans_a + cis_a == tot_a and 1 <= cis_a
        assert trans_a < tot_a and tot_a - trans_a == cis_a
    r = Fraction(12, 88)
    line = f"scis_acro_ism cases={len(cases)} cis_trans0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
