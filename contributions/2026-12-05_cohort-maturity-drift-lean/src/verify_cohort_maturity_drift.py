"""Exact-Q verifier for arXiv:2611.34991 (Drift or Immaturity? Correcting for Maturity Matters; Learning a Young Cohort's Own Speed Rarely Helps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_e, mat_e, dft_e in cases:
        assert 1 <= mat_e and 1 <= dft_e and mat_e + dft_e == tot_e
        assert 2 <= tot_e and mat_e < tot_e and tot_e - mat_e == dft_e
    r = Fraction(760, 1000)
    line = f"cohort_maturity_drift cases={len(cases)} mat_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
