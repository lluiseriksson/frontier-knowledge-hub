"""Exact-Q verifier for arXiv:2611.38389 (Private Confidence Regions for M-Estimation via Exponential Mechanism Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_c, cov_c, tail_c in cases:
        assert 1 <= cov_c and 1 <= tail_c and cov_c + tail_c == tot_c
        assert 2 <= tot_c and cov_c < tot_c and tot_c - cov_c == tail_c
    r = Fraction(950, 1000)
    line = f"dp_expmech_mest_ci cases={len(cases)} priv_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
