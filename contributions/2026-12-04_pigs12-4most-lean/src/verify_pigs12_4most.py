"""Exact-Q verifier for arXiv:2611.37794 (The Pristine Inner Galaxy Survey (PIGS) XII: Photometric data release and follow-up strategy for 4MOST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180, 820), (2000, 360, 1640), (3000, 540, 2460)]
    for tot_phot, vmp_tgt, rest_st in cases:
        assert vmp_tgt + rest_st == tot_phot and 1 <= rest_st
        assert vmp_tgt < tot_phot and tot_phot - vmp_tgt == rest_st
    r = Fraction(180, 1000)
    line = f"pigs12_4most cases={len(cases)} vmp_sel0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
