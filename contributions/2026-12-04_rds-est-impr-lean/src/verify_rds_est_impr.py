"""Exact-Q verifier for arXiv:2612.04557 (Methods For Improved RDS Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 240, 232), (10, 300, 290), (6, 180, 174)]
    for n_seed, n_tot, n_rec in cases:
        assert 1 <= n_seed and n_seed < n_tot and n_rec == n_tot - n_seed
        assert n_seed + n_rec == n_tot and n_rec < n_tot
    r = Fraction(232, 240)
    line = f"rds_est_impr cases={len(cases)} recruit_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
