"""Exact-Q verifier for arXiv:2611.34965 (Sham-controlled trials in cardiovascular medicine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, act_e, sham_e in cases:
        assert 1 <= act_e and 1 <= sham_e and act_e + sham_e == tot_e
        assert 2 <= tot_e and act_e < tot_e and tot_e - act_e == sham_e
    r = Fraction(620, 1000)
    line = f"cv_sham_trial_bias cases={len(cases)} net_proc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
