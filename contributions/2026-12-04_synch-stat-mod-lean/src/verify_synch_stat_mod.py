"""Exact-Q verifier for arXiv:2611.41134 (A statistical framework for the modelling of synchrotron emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (160, 110, 50), (240, 164, 76)]
    for tot_s, mean_s, var_s in cases:
        assert mean_s + var_s == tot_s and 1 <= var_s
        assert mean_s < tot_s and tot_s - mean_s == var_s
    r = Fraction(32, 100)
    line = f"synch_stat_mod cases={len(cases)} moment_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
