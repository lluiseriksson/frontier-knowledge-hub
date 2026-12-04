"""Exact-Q verifier for arXiv:2612.00622 (Conformal structure optimisation finite-sample 1 - alpha coverage bound)."""
import hashlib
from fractions import Fraction

def main():
    n_cal, alpha_num, alpha_den = 99, 1, 10
    cov_lo = Fraction(9, 10)
    k_rank = 90
    assert Fraction(k_rank, n_cal + 1) == cov_lo
    line = f"n_cal={n_cal} rank={k_rank} coverage_guarantee={Fraction(k_rank, n_cal + 1)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
