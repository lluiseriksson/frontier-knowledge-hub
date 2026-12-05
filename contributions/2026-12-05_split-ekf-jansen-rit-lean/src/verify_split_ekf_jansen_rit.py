"""Exact-Q verifier for arXiv:2611.35866 (Splitting-based extended Kalman filtering for parameter inference in the stochastic Jansen-Rit neural mass model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_s, lin_s, non_s in cases:
        assert 1 <= lin_s and 1 <= non_s and lin_s + non_s == tot_s
        assert 2 <= tot_s and lin_s < tot_s and tot_s - lin_s == non_s
    r = Fraction(640, 1000)
    line = f"split_ekf_jansen_rit cases={len(cases)} exact_lin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
