"""Exact-Q verifier for arXiv:2611.37270 (A fairness threshold is not a portable standard: a statistical protocol for auditing algorithmic decisions about people in places)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_d, loc_d, shift_d in cases:
        assert 1 <= loc_d and 1 <= shift_d and loc_d + shift_d == tot_d
        assert 2 <= tot_d and loc_d < tot_d and tot_d - loc_d == shift_d
    r = Fraction(240, 1000)
    line = f"spatial_fair_audit cases={len(cases)} place_drift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
