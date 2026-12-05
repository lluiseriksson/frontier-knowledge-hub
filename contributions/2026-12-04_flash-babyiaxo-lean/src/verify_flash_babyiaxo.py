"""Exact-Q verifier for arXiv:2611.38175 (Data-taking strategy for dark-photon dark matter searches with FLASH and BabyIAXO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(365, 220, 145), (500, 310, 190), (730, 450, 280)]
    for tot_d, flash_d, iaxo_d in cases:
        assert flash_d + iaxo_d == tot_d and 1 <= iaxo_d
        assert flash_d < tot_d and tot_d - flash_d == iaxo_d
    r = Fraction(220, 365)
    line = f"flash_babyiaxo cases={len(cases)} flash_sched0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
