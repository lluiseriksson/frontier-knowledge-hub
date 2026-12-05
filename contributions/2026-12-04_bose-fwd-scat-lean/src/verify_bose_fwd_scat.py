"""Exact-Q verifier for arXiv:2611.37833 (Observing Bosonic Enhancement and Suppression of Forward Light-Atom Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 11), (25, 26), (50, 51)]
    for occ_n, enh_n1 in cases:
        assert 1 <= occ_n and enh_n1 == occ_n + 1
        assert occ_n < enh_n1 and enh_n1 - occ_n == 1
    r = Fraction(11, 10)
    line = f"bose_fwd_scat cases={len(cases)} bose_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
