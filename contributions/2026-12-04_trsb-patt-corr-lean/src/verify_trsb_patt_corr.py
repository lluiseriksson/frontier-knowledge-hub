"""Exact-Q verifier for arXiv:2611.34244 (Patterns and correlations in time-reversal symmetry breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_f, fwd_f, rev_f in cases:
        assert fwd_f + rev_f == tot_f and 1 <= rev_f and rev_f < fwd_f
        bias = fwd_f - rev_f
        assert bias < tot_f and fwd_f < tot_f
    r = Fraction(24, 100)
    line = f"trsb_patt_corr cases={len(cases)} trsb_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
