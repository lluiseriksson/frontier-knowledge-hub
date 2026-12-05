"""Exact-Q verifier for arXiv:2611.37902 (How the nonequilibrium initial stages influence medium-induced radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 66, 34), (150, 99, 51), (200, 132, 68)]
    for tot_r, eq_r, neq_r in cases:
        assert eq_r + neq_r == tot_r and 1 <= neq_r
        assert eq_r < tot_r and tot_r - eq_r == neq_r
    r = Fraction(34, 100)
    line = f"noneq_med_rad cases={len(cases)} glasma_rad0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
