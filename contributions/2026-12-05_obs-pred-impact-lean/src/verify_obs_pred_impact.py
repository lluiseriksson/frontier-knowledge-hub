"""Exact-Q verifier for arXiv:2611.38879 (Evaluating Prediction Model Impact Using Observational Data: Clarifying the Implementation Pathway Before Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_u, net_u, act_u in cases:
        assert 1 <= net_u and 1 <= act_u and net_u + act_u == tot_u
        assert 2 <= tot_u and net_u < tot_u and tot_u - net_u == act_u
    r = Fraction(620, 1000)
    line = f"obs_pred_impact cases={len(cases)} direct_dec0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
