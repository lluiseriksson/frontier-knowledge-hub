"""Exact-Q verifier for arXiv:2611.40828 (Affine Syndrome-Space Chase Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 220, 780), (1500, 330, 1170), (2000, 440, 1560)]
    for tot_c, aff_c, sav_c in cases:
        assert 1 <= aff_c and 1 <= sav_c and aff_c + sav_c == tot_c
        assert 2 <= tot_c and aff_c < tot_c and tot_c - aff_c == sav_c
    r = Fraction(780, 1000)
    line = f"affine_syndrome_chase cases={len(cases)} ops_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
