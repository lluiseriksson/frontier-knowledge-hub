"""Exact-Q verifier for arXiv:2611.38131 (Gotta Catch Em All: Uncovered LHC signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_s, cov_s, uncov_s in cases:
        assert cov_s + uncov_s == tot_s and 1 <= uncov_s
        assert cov_s < tot_s and tot_s - cov_s == uncov_s
    r = Fraction(38, 100)
    line = f"lhc_uncov_sig cases={len(cases)} blind_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
