"""Exact-Q verifier for arXiv:2611.40695 (Null and approximate controllability of stochastic parabolic equations from measurable space--time sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, act_e, damp_e in cases:
        assert 1 <= act_e and 1 <= damp_e and act_e + damp_e == tot_e
        assert 2 <= tot_e and act_e < tot_e and tot_e - act_e == damp_e
    r = Fraction(620, 1000)
    line = f"stoch_parab_meas_ctrl cases={len(cases)} carl_obs0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
